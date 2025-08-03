import React from 'react';
import { LucideIcon } from 'lucide-react';

interface PlaceholderProps {
  title: string;
  description: string;
  icon: LucideIcon;
}

export default function Placeholder({ title, description, icon: Icon }: PlaceholderProps) {
  return (
    <div className="p-6">
      <div className="sf-card p-12 text-center">
        <div className="text-gray-400 mb-4">
          <Icon size={64} className="mx-auto" />
        </div>
        <h3 className="text-xl font-semibold text-gray-900 mb-2">{title}</h3>
        <p className="text-gray-600 max-w-md mx-auto">{description}</p>
        <div className="mt-6">
          <button className="sf-button-primary">
            Coming Soon
          </button>
        </div>
      </div>
    </div>
  );
}