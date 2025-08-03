import React from 'react';
import { Bell, Search, Plus } from 'lucide-react';

interface HeaderProps {
  activeTab: string;
  onCreateCase: () => void;
}

export default function Header({ activeTab, onCreateCase }: HeaderProps) {
  const getTitle = () => {
    switch (activeTab) {
      case 'dashboard': return 'Dashboard';
      case 'cases': return 'Cases';
      case 'customers': return 'Customers';
      case 'agents': return 'Agents';
      case 'reports': return 'Reports';
      case 'knowledge': return 'Knowledge Base';
      default: return 'Dashboard';
    }
  };

  return (
    <header className="bg-white border-b border-gray-200 px-6 py-4">
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold text-gray-900">{getTitle()}</h2>
          <p className="text-sm text-gray-600 mt-1">
            Manage customer service operations efficiently
          </p>
        </div>
        
        <div className="flex items-center space-x-4">
          <div className="relative">
            <input
              type="text"
              placeholder="Search cases, customers..."
              className="w-80 pl-10 pr-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-sf-blue-500 focus:border-transparent"
            />
            <Search className="absolute left-3 top-2.5 h-5 w-5 text-gray-400" />
          </div>
          
          {activeTab === 'cases' && (
            <button
              onClick={onCreateCase}
              className="sf-button-primary flex items-center space-x-2"
            >
              <Plus size={16} />
              <span>New Case</span>
            </button>
          )}
          
          <button className="relative p-2 text-gray-400 hover:text-gray-600">
            <Bell size={20} />
            <span className="absolute top-0 right-0 w-2 h-2 bg-red-500 rounded-full"></span>
          </button>
        </div>
      </div>
    </header>
  );
}