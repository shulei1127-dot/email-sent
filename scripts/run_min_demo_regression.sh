#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BACKEND_DIR="$ROOT_DIR/backend"
FRONTEND_DIR="$ROOT_DIR/frontend"

TMP_DIR="$(mktemp -d /tmp/min-demo-regression.XXXXXX)"
BACK_PID=""
FRONT_PID=""

cleanup() {
  if [[ -n "$BACK_PID" ]] && kill -0 "$BACK_PID" >/dev/null 2>&1; then
    kill "$BACK_PID" >/dev/null 2>&1 || true
    wait "$BACK_PID" 2>/dev/null || true
  fi
  if [[ -n "$FRONT_PID" ]] && kill -0 "$FRONT_PID" >/dev/null 2>&1; then
    kill "$FRONT_PID" >/dev/null 2>&1 || true
    wait "$FRONT_PID" 2>/dev/null || true
  fi
  rm -rf "$TMP_DIR"
}
trap cleanup EXIT

assert_eq() {
  local actual="$1"
  local expected="$2"
  local message="$3"
  if [[ "$actual" != "$expected" ]]; then
    echo "[FAIL] $message (expected=$expected actual=$actual)"
    exit 1
  fi
}

assert_contains() {
  local value="$1"
  local expected_substring="$2"
  local message="$3"
  if [[ "$value" != *"$expected_substring"* ]]; then
    echo "[FAIL] $message (expected to contain: $expected_substring, actual: $value)"
    exit 1
  fi
}

wait_http() {
  local url="$1"
  local retries="${2:-40}"
  local i
  for ((i = 1; i <= retries; i++)); do
    if curl -s -o /dev/null "$url"; then
      return 0
    fi
    sleep 1
  done
  echo "[FAIL] service not ready: $url"
  exit 1
}

verify_login_failure_case() {
  local case_name="$1"
  local username="$2"
  local password="$3"
  local prefix="$4"

  local login_code login_location reports_code reports_location

  echo "[STEP] Verify login failure: $case_name"
  login_code="$(curl -s -o "$TMP_DIR/${prefix}_body.txt" -D "$TMP_DIR/${prefix}_headers.txt" -c "$TMP_DIR/${prefix}_cookie.txt" \
    -w '%{http_code}' -X POST http://127.0.0.1:3000/login/submit \
    -H 'Content-Type: application/x-www-form-urlencoded' \
    --data-urlencode "username=$username" \
    --data-urlencode "password=$password" \
    --data-urlencode 'next=/reports')"
  login_location="$(awk 'BEGIN{IGNORECASE=1} /^location:/{print $2}' "$TMP_DIR/${prefix}_headers.txt" | tr -d '\r')"
  assert_eq "$login_code" "303" "$case_name login submit status"
  assert_contains "$login_location" "/login" "$case_name login redirect path"
  assert_contains "$login_location" "error=" "$case_name login redirect error message"
  if grep -q 'auth_token' "$TMP_DIR/${prefix}_cookie.txt"; then
    echo "[FAIL] auth_token cookie should not be set on $case_name"
    exit 1
  fi

  reports_code="$(curl -s -o "$TMP_DIR/${prefix}_reports_body.html" -D "$TMP_DIR/${prefix}_reports_headers.txt" -b "$TMP_DIR/${prefix}_cookie.txt" -w '%{http_code}' http://127.0.0.1:3000/reports)"
  reports_location="$(awk 'BEGIN{IGNORECASE=1} /^location:/{print $2}' "$TMP_DIR/${prefix}_reports_headers.txt" | tr -d '\r')"
  assert_eq "$reports_code" "307" "$case_name /reports status"
  assert_contains "$reports_location" "/login" "$case_name /reports redirect"
}

echo "[STEP] Start PostgreSQL"
cd "$ROOT_DIR"
docker compose up -d postgres >"$TMP_DIR/pg_up.log" 2>&1

echo "[STEP] Run migration + seed users + seed refs"
cd "$BACKEND_DIR"
source .venv/bin/activate
alembic upgrade head >"$TMP_DIR/alembic.log" 2>&1
python scripts/seed_test_user.py >"$TMP_DIR/seed_user.log" 2>&1
python scripts/seed_demo_refs.py >"$TMP_DIR/seed_refs.log" 2>&1

CUSTOMER_ID="$(awk -F= '/^customer_id=/{print $2}' "$TMP_DIR/seed_refs.log" | tail -n1)"
DEVICE_ID="$(awk -F= '/^device_id=/{print $2}' "$TMP_DIR/seed_refs.log" | tail -n1)"
INSPECTOR_ID="$(awk -F= '/^inspector_id=/{print $2}' "$TMP_DIR/seed_refs.log" | tail -n1)"

if [[ -z "$CUSTOMER_ID" || -z "$DEVICE_ID" || -z "$INSPECTOR_ID" ]]; then
  echo "[FAIL] failed to parse seeded reference ids"
  cat "$TMP_DIR/seed_refs.log"
  exit 1
fi

echo "[STEP] Build + start frontend and backend"
cd "$FRONTEND_DIR"
npm run build >"$TMP_DIR/frontend_build.log" 2>&1

(
  cd "$BACKEND_DIR"
  source .venv/bin/activate
  uvicorn app.main:app --host 127.0.0.1 --port 8000 >"$TMP_DIR/backend.log" 2>&1
) &
BACK_PID=$!

(
  cd "$FRONTEND_DIR"
  npm run start >"$TMP_DIR/frontend.log" 2>&1
) &
FRONT_PID=$!

wait_http "http://127.0.0.1:8000/"
wait_http "http://127.0.0.1:3000/login"

echo "[STEP] Verify unauthenticated /reports is blocked"
UNAUTH_CODE="$(curl -s -o "$TMP_DIR/unauth_body.html" -D "$TMP_DIR/unauth_headers.txt" -w '%{http_code}' http://127.0.0.1:3000/reports)"
UNAUTH_LOCATION="$(awk 'BEGIN{IGNORECASE=1} /^location:/{print $2}' "$TMP_DIR/unauth_headers.txt" | tr -d '\r')"
assert_eq "$UNAUTH_CODE" "307" "unauthenticated /reports status"
assert_contains "$UNAUTH_LOCATION" "/login" "unauthenticated /reports redirect"

verify_login_failure_case "wrong-password" "admin" "wrong-password" "bad_login"
verify_login_failure_case "empty-username" "" "admin123456" "empty_username"
verify_login_failure_case "empty-password" "admin" "" "empty_password"

echo "[STEP] Verify login success"
LOGIN_CODE="$(curl -s -o "$TMP_DIR/login_body.txt" -D "$TMP_DIR/login_headers.txt" -c "$TMP_DIR/cookie.txt" \
  -w '%{http_code}' -X POST http://127.0.0.1:3000/login/submit \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  --data-urlencode 'username=admin' \
  --data-urlencode 'password=admin123456' \
  --data-urlencode 'next=/reports')"
LOGIN_LOCATION="$(awk 'BEGIN{IGNORECASE=1} /^location:/{print $2}' "$TMP_DIR/login_headers.txt" | tr -d '\r')"
assert_eq "$LOGIN_CODE" "303" "login submit status"
assert_contains "$LOGIN_LOCATION" "/reports" "login redirect"
if ! grep -q 'auth_token' "$TMP_DIR/cookie.txt"; then
  echo "[FAIL] auth_token cookie was not set"
  exit 1
fi

echo "[STEP] Verify authenticated /reports access"
AUTH_REPORTS_CODE="$(curl -s -o "$TMP_DIR/reports_after_login.html" -b "$TMP_DIR/cookie.txt" -w '%{http_code}' http://127.0.0.1:3000/reports)"
assert_eq "$AUTH_REPORTS_CODE" "200" "authenticated /reports status"
if ! grep -q '报告列表' "$TMP_DIR/reports_after_login.html"; then
  echo "[FAIL] reports page content check failed"
  exit 1
fi

echo "[STEP] Create report via frontend"
REPORT_NO="RPT-SMOKE-$(date +%s)"
INSPECTION_DATE="$(date +%F)"
CREATE_CODE="$(curl -s -o "$TMP_DIR/create_body.txt" -D "$TMP_DIR/create_headers.txt" -b "$TMP_DIR/cookie.txt" \
  -w '%{http_code}' -X POST http://127.0.0.1:3000/reports/create \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  --data-urlencode "report_no=$REPORT_NO" \
  --data-urlencode 'title=Smoke Regression Report' \
  --data-urlencode "customer_id=$CUSTOMER_ID" \
  --data-urlencode "device_id=$DEVICE_ID" \
  --data-urlencode "inspector_id=$INSPECTOR_ID" \
  --data-urlencode "inspection_date=$INSPECTION_DATE" \
  --data-urlencode 'status=uploaded' \
  --data-urlencode "file_path=/placeholder/$REPORT_NO.pdf" \
  --data-urlencode 'notes=smoke regression')"
CREATE_LOCATION="$(awk 'BEGIN{IGNORECASE=1} /^location:/{print $2}' "$TMP_DIR/create_headers.txt" | tr -d '\r')"
assert_eq "$CREATE_CODE" "303" "report create submit status"
assert_contains "$CREATE_LOCATION" "/reports/" "report create redirect"
REPORT_ID="$(echo "$CREATE_LOCATION" | sed -E 's#^.*/reports/([0-9]+).*$#\1#')"
if [[ ! "$REPORT_ID" =~ ^[0-9]+$ ]]; then
  echo "[FAIL] failed to parse report id from create redirect: $CREATE_LOCATION"
  exit 1
fi

echo "[STEP] Verify list contains created report"
LIST_CODE="$(curl -s -o "$TMP_DIR/reports_after_create.html" -b "$TMP_DIR/cookie.txt" -w '%{http_code}' http://127.0.0.1:3000/reports)"
assert_eq "$LIST_CODE" "200" "reports list after create status"
if ! grep -q "$REPORT_NO" "$TMP_DIR/reports_after_create.html"; then
  echo "[FAIL] created report not found in list"
  exit 1
fi

echo "[STEP] Verify detail opens created report"
if [[ "$CREATE_LOCATION" == http* ]]; then
  DETAIL_URL="$CREATE_LOCATION"
else
  DETAIL_URL="http://127.0.0.1:3000$CREATE_LOCATION"
fi
DETAIL_CODE="$(curl -s -o "$TMP_DIR/detail_after_create.html" -b "$TMP_DIR/cookie.txt" -w '%{http_code}' "$DETAIL_URL")"
assert_eq "$DETAIL_CODE" "200" "report detail status"
if ! grep -q "$REPORT_NO" "$TMP_DIR/detail_after_create.html"; then
  echo "[FAIL] created report not found in detail page"
  exit 1
fi
if ! grep -q 'AI 审核状态' "$TMP_DIR/detail_after_create.html" || ! grep -q 'pending' "$TMP_DIR/detail_after_create.html"; then
  echo "[FAIL] initial ai review status is not pending in detail page"
  exit 1
fi
if ! grep -q '邮件发送状态' "$TMP_DIR/detail_after_create.html" || ! grep -q 'pending' "$TMP_DIR/detail_after_create.html"; then
  echo "[FAIL] initial email send status is not pending in detail page"
  exit 1
fi

echo "[STEP] Submit AI review placeholder via frontend"
AI_REVIEW_SUBMIT_CODE="$(curl -s -o "$TMP_DIR/ai_review_submit_body.txt" -D "$TMP_DIR/ai_review_submit_headers.txt" -b "$TMP_DIR/cookie.txt" \
  -w '%{http_code}' -X POST "http://127.0.0.1:3000/reports/$REPORT_ID/ai-review")"
AI_REVIEW_SUBMIT_LOCATION="$(awk 'BEGIN{IGNORECASE=1} /^location:/{print $2}' "$TMP_DIR/ai_review_submit_headers.txt" | tr -d '\r')"
assert_eq "$AI_REVIEW_SUBMIT_CODE" "303" "ai review submit status"
assert_contains "$AI_REVIEW_SUBMIT_LOCATION" "/reports/$REPORT_ID" "ai review submit redirect"

echo "[STEP] Verify AI review status change in API detail"
API_DETAIL_AFTER_REVIEW="$(curl -s "http://127.0.0.1:8000/api/v1/reports/$REPORT_ID")"
if [[ "$API_DETAIL_AFTER_REVIEW" != *"\"ai_review_status\":\"reviewed\""* ]]; then
  echo "[FAIL] ai review status was not updated to reviewed"
  echo "$API_DETAIL_AFTER_REVIEW"
  exit 1
fi
if [[ "$API_DETAIL_AFTER_REVIEW" != *"\"ai_review_result\":\"mocked"* ]]; then
  echo "[FAIL] ai review result was not updated with mocked placeholder"
  echo "$API_DETAIL_AFTER_REVIEW"
  exit 1
fi

echo "[STEP] Verify AI review placeholder in detail page"
DETAIL_AFTER_REVIEW_CODE="$(curl -s -o "$TMP_DIR/detail_after_review.html" -b "$TMP_DIR/cookie.txt" -w '%{http_code}' "http://127.0.0.1:3000/reports/$REPORT_ID")"
assert_eq "$DETAIL_AFTER_REVIEW_CODE" "200" "report detail status after ai review"
if ! grep -q 'AI 审核状态' "$TMP_DIR/detail_after_review.html" || ! grep -q 'reviewed' "$TMP_DIR/detail_after_review.html"; then
  echo "[FAIL] reviewed ai status not shown in detail page"
  exit 1
fi
if ! grep -q 'AI 审核结果' "$TMP_DIR/detail_after_review.html" || ! grep -q 'mocked' "$TMP_DIR/detail_after_review.html"; then
  echo "[FAIL] mocked ai result not shown in detail page"
  exit 1
fi

echo "[STEP] Submit email placeholder via frontend"
EMAIL_SEND_CODE="$(curl -s -o "$TMP_DIR/email_send_body.txt" -D "$TMP_DIR/email_send_headers.txt" -b "$TMP_DIR/cookie.txt" \
  -w '%{http_code}' -X POST "http://127.0.0.1:3000/reports/$REPORT_ID/send-email")"
EMAIL_SEND_LOCATION="$(awk 'BEGIN{IGNORECASE=1} /^location:/{print $2}' "$TMP_DIR/email_send_headers.txt" | tr -d '\r')"
assert_eq "$EMAIL_SEND_CODE" "303" "email send submit status"
assert_contains "$EMAIL_SEND_LOCATION" "/reports/$REPORT_ID" "email send redirect"

echo "[STEP] Verify email send status change in API detail"
API_DETAIL_AFTER_EMAIL_SEND="$(curl -s "http://127.0.0.1:8000/api/v1/reports/$REPORT_ID")"
if [[ "$API_DETAIL_AFTER_EMAIL_SEND" != *"\"email_send_status\":\"sent\""* ]]; then
  echo "[FAIL] email send status was not updated to sent"
  echo "$API_DETAIL_AFTER_EMAIL_SEND"
  exit 1
fi
if [[ "$API_DETAIL_AFTER_EMAIL_SEND" != *"\"email_send_result\":\"mocked"* ]]; then
  echo "[FAIL] email send result was not updated with mocked placeholder"
  echo "$API_DETAIL_AFTER_EMAIL_SEND"
  exit 1
fi

echo "[STEP] Verify email placeholder in detail page"
DETAIL_AFTER_EMAIL_SEND_CODE="$(curl -s -o "$TMP_DIR/detail_after_email_send.html" -b "$TMP_DIR/cookie.txt" -w '%{http_code}' "http://127.0.0.1:3000/reports/$REPORT_ID")"
assert_eq "$DETAIL_AFTER_EMAIL_SEND_CODE" "200" "report detail status after email send"
if ! grep -q '邮件发送状态' "$TMP_DIR/detail_after_email_send.html" || ! grep -q 'sent' "$TMP_DIR/detail_after_email_send.html"; then
  echo "[FAIL] sent email status not shown in detail page"
  exit 1
fi
if ! grep -q '邮件发送结果' "$TMP_DIR/detail_after_email_send.html" || ! grep -q 'mocked' "$TMP_DIR/detail_after_email_send.html"; then
  echo "[FAIL] mocked email result not shown in detail page"
  exit 1
fi

echo "[STEP] Verify logout and re-block"
LOGOUT_CODE="$(curl -s -o "$TMP_DIR/logout_body.txt" -D "$TMP_DIR/logout_headers.txt" -b "$TMP_DIR/cookie.txt" -c "$TMP_DIR/cookie.txt" -w '%{http_code}' http://127.0.0.1:3000/logout)"
LOGOUT_LOCATION="$(awk 'BEGIN{IGNORECASE=1} /^location:/{print $2}' "$TMP_DIR/logout_headers.txt" | tr -d '\r')"
assert_eq "$LOGOUT_CODE" "303" "logout status"
assert_contains "$LOGOUT_LOCATION" "/login" "logout redirect"

POST_LOGOUT_CODE="$(curl -s -o "$TMP_DIR/post_logout_body.html" -D "$TMP_DIR/post_logout_headers.txt" -b "$TMP_DIR/cookie.txt" -w '%{http_code}' http://127.0.0.1:3000/reports)"
POST_LOGOUT_LOCATION="$(awk 'BEGIN{IGNORECASE=1} /^location:/{print $2}' "$TMP_DIR/post_logout_headers.txt" | tr -d '\r')"
assert_eq "$POST_LOGOUT_CODE" "307" "post-logout /reports status"
assert_contains "$POST_LOGOUT_LOCATION" "/login" "post-logout /reports redirect"

echo "[PASS] minimal demo regression passed"
echo "[INFO] created_report_no=$REPORT_NO"
