import { useState, useEffect } from 'react';
import { supabase } from '../lib/supabase';
import { Case } from '../types';

export function useCases() {
  const [cases, setCases] = useState<Case[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchCases();
  }, []);

  const fetchCases = async () => {
    try {
      setLoading(true);
      const { data, error } = await supabase
        .from('cases')
        .select(`
          *,
          customer:customers(*),
          assigned_agent:agents(*)
        `)
        .order('created_at', { ascending: false });

      if (error) throw error;
      setCases(data || []);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred');
    } finally {
      setLoading(false);
    }
  };

  const createCase = async (caseData: Partial<Case>) => {
    try {
      const { data, error } = await supabase
        .from('cases')
        .insert([{
          ...caseData,
          case_number: `CASE-${Date.now()}`,
          status: 'New',
          created_at: new Date().toISOString(),
          updated_at: new Date().toISOString(),
        }])
        .select()
        .single();

      if (error) throw error;
      
      setCases(prev => [data, ...prev]);
      return data;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create case');
      throw err;
    }
  };

  const updateCase = async (id: string, updates: Partial<Case>) => {
    try {
      const { data, error } = await supabase
        .from('cases')
        .update({
          ...updates,
          updated_at: new Date().toISOString(),
        })
        .eq('id', id)
        .select()
        .single();

      if (error) throw error;
      
      setCases(prev => prev.map(c => c.id === id ? { ...c, ...data } : c));
      return data;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update case');
      throw err;
    }
  };

  return {
    cases,
    loading,
    error,
    fetchCases,
    createCase,
    updateCase,
  };
}