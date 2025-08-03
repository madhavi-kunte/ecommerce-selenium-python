import React, { useState } from 'react';
import { Users, UserCheck, BarChart3, HelpCircle } from 'lucide-react';
import Sidebar from './components/Layout/Sidebar';
import Header from './components/Layout/Header';
import Dashboard from './components/Dashboard/Dashboard';
import Cases from './components/Cases/Cases';
import Placeholder from './components/Placeholder';

function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [createCaseCallback, setCreateCaseCallback] = useState<(() => void) | null>(null);

  const handleCreateCase = () => {
    if (createCaseCallback) {
      createCaseCallback();
    }
  };

  const renderContent = () => {
    switch (activeTab) {
      case 'dashboard':
        return <Dashboard />;
      case 'cases':
        return <Cases onCreateCase={setCreateCaseCallback} />;
      case 'customers':
        return (
          <Placeholder
            title="Customer Management"
            description="Manage customer profiles, contact information, and service history. Track customer interactions and preferences."
            icon={Users}
          />
        );
      case 'agents':
        return (
          <Placeholder
            title="Agent Management"
            description="Manage service agents, workload distribution, and performance metrics. Optimize team productivity."
            icon={UserCheck}
          />
        );
      case 'reports':
        return (
          <Placeholder
            title="Reports & Analytics"
            description="Generate detailed reports on case resolution times, agent performance, and customer satisfaction metrics."
            icon={BarChart3}
          />
        );
      case 'knowledge':
        return (
          <Placeholder
            title="Knowledge Base"
            description="Build and maintain a comprehensive knowledge base for agents and customers. Improve resolution efficiency."
            icon={HelpCircle}
          />
        );
      default:
        return <Dashboard />;
    }
  };

  return (
    <div className="flex h-screen bg-gray-50">
      <Sidebar activeTab={activeTab} onTabChange={setActiveTab} />
      <div className="flex-1 flex flex-col overflow-hidden">
        <Header activeTab={activeTab} onCreateCase={handleCreateCase} />
        <main className="flex-1 overflow-y-auto">
          {renderContent()}
        </main>
      </div>
    </div>
  );
}

export default App;