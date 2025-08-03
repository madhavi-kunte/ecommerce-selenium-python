import { useState, useEffect } from 'react';
import { supabase } from '../lib/supabase';
import { DashboardMetrics } from '../types';

export function useMetrics() {
  const [metrics, setMetrics] = useState<DashboardMetrics | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchMetrics();
  }, []);

  const fetchMetrics = async () => {
    try {
      setLoading(true);
      
      // Get total cases count
      const { count: totalCases } = await supabase
        .from('cases')
        .select('*', { count: 'exact', head: true });

      // Get cases by status
      const { data: statusData } = await supabase
        .from('cases')
        .select('status')
        .in('status', ['New', 'In Progress', 'Resolved', 'Closed']);

      // Get high priority cases
      const { count: highPriorityCases } = await supabase
        .from('cases')
        .select('*', { count: 'exact', head: true })
        .eq('priority', 'High')
        .neq('status', 'Closed');

      // Calculate status counts
      const statusCounts = statusData?.reduce((acc, case_item) => {
        acc[case_item.status] = (acc[case_item.status] || 0) + 1;
        return acc;
      }, {} as Record<string, number>) || {};

      setMetrics({
        total_cases: totalCases || 0,
        new_cases: statusCounts['New'] || 0,
        in_progress_cases: statusCounts['In Progress'] || 0,
        resolved_cases: statusCounts['Resolved'] || 0,
        closed_cases: statusCounts['Closed'] || 0,
        avg_resolution_time: 24, // Mock data - in real app calculate from resolved cases
        high_priority_cases: highPriorityCases || 0,
      });
    } catch (error) {
      console.error('Error fetching metrics:', error);
    } finally {
      setLoading(false);
    }
  };

  return { metrics, loading, fetchMetrics };
}