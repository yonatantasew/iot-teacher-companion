import React from 'react';

export type TabKey = 'lecture' | 'notes' | 'slides' | 'sim' | 'lab' | 'exam';

interface TabNavProps {
  currentTab: TabKey;
  onSelectTab: (tab: TabKey) => void;
}

const TABS: { key: TabKey; label: string; icon: string }[] = [
  { key: 'lecture', label: 'Master Lecture', icon: '📖' },
  { key: 'notes', label: 'Teacher Notes', icon: '📝' },
  { key: 'slides', label: 'Presentation Slides', icon: '📽️' },
  { key: 'sim', label: 'Active Simulator', icon: '⚡' },
  { key: 'lab', label: 'Lab & Troubleshooting', icon: '🧪' },
  { key: 'exam', label: 'Qualification Exam', icon: '🎓' },
];

export const TabNav: React.FC<TabNavProps> = ({ currentTab, onSelectTab }) => {
  return (
    <div className="flex items-center gap-1.5 p-2 bg-zinc-950/60 border-b border-zinc-800/80 overflow-x-auto">
      {TABS.map((tab) => {
        const isActive = currentTab === tab.key;
        return (
          <button
            key={tab.key}
            onClick={() => onSelectTab(tab.key)}
            className={`px-4 py-2 text-xs font-semibold rounded-lg flex items-center gap-2 transition-all whitespace-nowrap cursor-pointer ${
              isActive
                ? 'bg-zinc-800 text-white border border-zinc-700 shadow-sm'
                : 'text-zinc-400 hover:text-zinc-200 hover:bg-zinc-900/60'
            }`}
          >
            <span>{tab.icon}</span>
            <span>{tab.label}</span>
          </button>
        );
      })}
    </div>
  );
};
