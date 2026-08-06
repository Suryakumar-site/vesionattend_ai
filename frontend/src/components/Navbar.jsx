import React from 'react';
import { Bell, Search, Radio } from 'lucide-react';

export const Navbar = ({ title }) => {
  return (
    <header className="h-16 glass-panel border-b border-dark-border px-8 flex items-center justify-between sticky top-0 z-10">
      <div className="flex items-center gap-4">
        <h2 className="text-xl font-bold text-white capitalize">{title}</h2>
        <span className="flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
          <Radio className="w-3.5 h-3.5 animate-pulse" />
          AI Engine Online
        </span>
      </div>

      <div className="flex items-center gap-4">
        {/* Search Bar */}
        <div className="relative">
          <Search className="w-4 h-4 text-dark-muted absolute left-3 top-1/2 -translate-y-1/2" />
          <input 
            type="text" 
            placeholder="Search students, classes, logs..." 
            className="bg-dark-card border border-dark-border rounded-xl pl-9 pr-4 py-1.5 text-xs text-white placeholder-dark-muted focus:outline-none focus:border-brand-500 w-64 transition-all"
          />
        </div>

        {/* Notifications */}
        <button className="relative p-2 text-dark-muted hover:text-white bg-dark-card border border-dark-border rounded-xl transition-colors">
          <Bell className="w-4 h-4" />
          <span className="absolute top-1 right-1 w-2 h-2 rounded-full bg-brand-500"></span>
        </button>
      </div>
    </header>
  );
};
