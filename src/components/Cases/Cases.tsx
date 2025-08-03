import React, { useState } from 'react';
import { Filter, RefreshCw } from 'lucide-react';
import CaseList from './CaseList';
import CaseModal from './CaseModal';
import { useCases } from '../../hooks/useCases';
import { Case } from '../../types';

interface CasesProps {
  onCreateCase: () => void;
}

export default function Cases({ onCreateCase }: CasesProps) {
  const { cases, loading, createCase, updateCase } = useCases();
  const [selectedCase, setSelectedCase] = useState<Case | null>(null);
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [statusFilter, setStatusFilter] = useState('All');

  const filteredCases = cases.filter(case_item => 
    statusFilter === 'All' || case_item.status === statusFilter
  );

  const handleCaseClick = (case_item: Case) => {
    setSelectedCase(case_item);
    setIsModalOpen(true);
  };

  const handleCreateCase = async (caseData: Partial<Case>) => {
    try {
      await createCase(caseData);
    } catch (error) {
      console.error('Failed to create case:', error);
    }
  };

  const handleUpdateCase = async (caseData: Partial<Case>) => {
    if (selectedCase) {
      try {
        await updateCase(selectedCase.id, caseData);
      } catch (error) {
        console.error('Failed to update case:', error);
      }
    }
  };

  React.useEffect(() => {
    onCreateCase(() => setIsModalOpen(true));
  }, [onCreateCase]);

  if (loading) {
    return (
      <div className="p-6">
        <div className="animate-pulse">
          <div className="sf-card p-6">
            <div className="space-y-4">
              {[...Array(5)].map((_, i) => (
                <div key={i} className="h-16 bg-gray-200 rounded"></div>
              ))}
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="p-6">
      {/* Filters */}
      <div className="mb-6 flex items-center justify-between">
        <div className="flex items-center space-x-4">
          <div className="flex items-center space-x-2">
            <Filter size={16} className="text-gray-500" />
            <select
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value)}
              className="border border-gray-300 rounded-md px-3 py-1 text-sm focus:ring-2 focus:ring-sf-blue-500 focus:border-transparent"
            >
              <option value="All">All Status</option>
              <option value="New">New</option>
              <option value="In Progress">In Progress</option>
              <option value="Resolved">Resolved</option>
              <option value="Closed">Closed</option>
            </select>
          </div>
        </div>
        
        <button className="sf-button-secondary flex items-center space-x-2">
          <RefreshCw size={16} />
          <span>Refresh</span>
        </button>
      </div>

      {/* Case List */}
      <CaseList cases={filteredCases} onCaseClick={handleCaseClick} />

      {/* Case Modal */}
      <CaseModal
        isOpen={isModalOpen}
        onClose={() => {
          setIsModalOpen(false);
          setSelectedCase(null);
        }}
        onSubmit={selectedCase ? handleUpdateCase : handleCreateCase}
        case_item={selectedCase || undefined}
      />
    </div>
  );
}