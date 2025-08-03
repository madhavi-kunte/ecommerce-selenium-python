export interface Case {
  id: string;
  case_number: string;
  subject: string;
  description: string;
  status: 'New' | 'In Progress' | 'Resolved' | 'Closed';
  priority: 'High' | 'Medium' | 'Low';
  customer_id: string;
  assigned_agent_id?: string;
  created_at: string;
  updated_at: string;
  resolved_at?: string;
  customer?: Customer;
  assigned_agent?: Agent;
}

export interface Customer {
  id: string;
  name: string;
  email: string;
  phone?: string;
  company?: string;
  created_at: string;
}

export interface Agent {
  id: string;
  name: string;
  email: string;
  department: string;
  active_cases: number;
  created_at: string;
}

export interface CaseActivity {
  id: string;
  case_id: string;
  agent_id: string;
  activity_type: 'Comment' | 'Status Change' | 'Assignment' | 'Resolution';
  description: string;
  created_at: string;
  agent?: Agent;
}

export interface DashboardMetrics {
  total_cases: number;
  new_cases: number;
  in_progress_cases: number;
  resolved_cases: number;
  closed_cases: number;
  avg_resolution_time: number;
  high_priority_cases: number;
}