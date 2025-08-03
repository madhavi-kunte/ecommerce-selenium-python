import React from 'react';
import { 
  FolderOpen, 
  Clock, 
  CheckCircle, 
  XCircle,
  AlertTriangle,
  TrendingUp
} from 'lucide-react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, LineChart, Line } from 'recharts';
import MetricCard from './MetricCard';
import { useMetrics } from '../../hooks/useMetrics';

const caseVolumeData = [
  { name: 'Mon', cases: 24 },
  { name: 'Tue', cases: 31 },
  { name: 'Wed', cases: 28 },
  { name: 'Thu', cases: 35 },
  { name: 'Fri', cases: 42 },
  { name: 'Sat', cases: 18 },
  { name: 'Sun', cases: 12 },
];

const resolutionTrend = [
  { name: 'Week 1', resolved: 85, target: 90 },
  { name: 'Week 2', resolved: 88, target: 90 },
  { name: 'Week 3', resolved: 92, target: 90 },
  { name: 'Week 4', resolved: 87, target: 90 },
];

export default function Dashboard() {
  const { metrics, loading } = useMetrics();

  if (loading) {
    return (
      <div className="p-6">
        <div className="animate-pulse">
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            {[...Array(4)].map((_, i) => (
              <div key={i} className="sf-card p-6">
                <div className="h-4 bg-gray-200 rounded w-3/4 mb-4"></div>
                <div className="h-8 bg-gray-200 rounded w-1/2"></div>
              </div>
            ))}
          </div>
        </div>
      </div>
    );
  }

  if (!metrics) return null;

  return (
    <div className="p-6 space-y-6">
      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <MetricCard
          title="Total Cases"
          value={metrics.total_cases}
          change="+12% from last month"
          changeType="positive"
          icon={FolderOpen}
          color="bg-sf-blue-500"
        />
        <MetricCard
          title="Avg Resolution Time"
          value={`${metrics.avg_resolution_time}h`}
          change="-8% from last month"
          changeType="positive"
          icon={Clock}
          color="bg-green-500"
        />
        <MetricCard
          title="Resolution Rate"
          value="92%"
          change="+3% from last month"
          changeType="positive"
          icon={CheckCircle}
          color="bg-emerald-500"
        />
        <MetricCard
          title="High Priority"
          value={metrics.high_priority_cases}
          change="Same as last month"
          changeType="neutral"
          icon={AlertTriangle}
          color="bg-orange-500"
        />
      </div>

      {/* Case Status Overview */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 sf-card p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Case Volume Trend</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={caseVolumeData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="cases" fill="#0176d3" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="sf-card p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Case Status</h3>
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center space-x-3">
                <div className="w-3 h-3 bg-blue-500 rounded-full"></div>
                <span className="text-sm text-gray-600">New</span>
              </div>
              <span className="font-semibold">{metrics.new_cases}</span>
            </div>
            <div className="flex items-center justify-between">
              <div className="flex items-center space-x-3">
                <div className="w-3 h-3 bg-yellow-500 rounded-full"></div>
                <span className="text-sm text-gray-600">In Progress</span>
              </div>
              <span className="font-semibold">{metrics.in_progress_cases}</span>
            </div>
            <div className="flex items-center justify-between">
              <div className="flex items-center space-x-3">
                <div className="w-3 h-3 bg-green-500 rounded-full"></div>
                <span className="text-sm text-gray-600">Resolved</span>
              </div>
              <span className="font-semibold">{metrics.resolved_cases}</span>
            </div>
            <div className="flex items-center justify-between">
              <div className="flex items-center space-x-3">
                <div className="w-3 h-3 bg-gray-500 rounded-full"></div>
                <span className="text-sm text-gray-600">Closed</span>
              </div>
              <span className="font-semibold">{metrics.closed_cases}</span>
            </div>
          </div>
        </div>
      </div>

      {/* Resolution Performance */}
      <div className="sf-card p-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">Resolution Performance</h3>
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={resolutionTrend}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="name" />
            <YAxis domain={[80, 100]} />
            <Tooltip />
            <Line type="monotone" dataKey="resolved" stroke="#10b981" strokeWidth={2} />
            <Line type="monotone" dataKey="target" stroke="#ef4444" strokeWidth={2} strokeDasharray="5 5" />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}