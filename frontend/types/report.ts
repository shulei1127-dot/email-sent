export interface ReportSummary {
  id: number;
  report_no: string;
  title: string;
  status: string;
  ai_review_status: string;
  email_send_status: string;
  inspection_date: string | null;
}

export interface ReportDetail {
  id: number;
  report_no: string;
  title: string;
  customer_id: number;
  device_id: number;
  inspector_id: number;
  created_by_user_id: number | null;
  inspection_date: string | null;
  status: string;
  ai_review_status: string;
  ai_review_result: string | null;
  email_send_status: string;
  email_send_result: string | null;
  file_path: string | null;
  notes: string | null;
  created_at: string;
  updated_at: string;
}

export interface ReportCreateInput {
  report_no: string;
  title: string;
  customer_id: number;
  device_id: number;
  inspector_id: number;
  inspection_date?: string;
  status?: string;
  file_path?: string;
  notes?: string;
  created_by_user_id?: number;
}
