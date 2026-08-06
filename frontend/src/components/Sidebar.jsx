import React from 'react';
import { 
  LayoutDashboard, 
  Camera, 
  Users, 
  Building2, 
  Calendar, 
  ClipboardCheck, 
  BarChart3, 
  ShieldCheck,
  LogOut 
} from 'lucide-react';
import { useAuth } from '../context/AuthContext';

export const Sidebar = ({ activeTab, setActiveTab }) => {
  const { user, logout } = useAuth();

  const navItems = [
    { id: 'dashboard', label: 'Dashboard', icon: LayoutDashboard },
    { id: 'monitor', label: 'Live Camera Monitor', icon: Camera },
    { id: 'students', label: 'Student Registry', icon: Users },
    { id: 'classrooms', label: 'Classrooms & RTSP', icon: Building2 },
    { id: 'attendance', label: 'Attendance Logs', icon: ClipboardCheck },
    { id: 'reports', label: 'Analytics & Reports', icon: BarChart3 },
  ];

  return (
    <aside className="w-64 glass-panel border-r border-dark-border flex flex-col justify-between h-screen sticky top-0">
      <div>
        {/* Brand Header */}
        <div className="p-6 border-b border-dark-border flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-brand-600 to-indigo-400 flex items-center justify-center shadow-lg glow-effect">
            <ShieldCheck className="w-6 h-6 text-white" />
          </div>
          <div>
            <h1 className="font-bold text-lg leading-tight bg-clip-text text-transparent bg-gradient-to-r from-white to-gray-400">
              VisionAttend
            </h1>
            <span className="text-xs text-brand-500 font-medium tracking-wider uppercase">AI Smart System</span>
          </div>
        </div>

        {/* Navigation Items */}
        <nav className="p-4 space-y-1.5">
          {navItems.map((item) => {
            const Icon = item.icon;
            const isActive = activeTab === item.id;
            return (
              <button
                key={item.id}
                onClick={() => setActiveTab(item.id)}
                className={`w-full flex items-center gap-3.5 px-4 py-3 rounded-xl font-medium text-sm transition-all duration-200 ${
                  isActive 
                    ? 'bg-gradient-to-r from-brand-600 to-brand-700 text-white shadow-md glow-effect' 
                    : 'text-dark-muted hover:text-white hover:bg-dark-card/60'
                }`}
              >
                <Icon className={`w-5 h-5 ${isActive ? 'text-white' : 'text-dark-muted'}`} />
                <span>{item.label}</span>
              </button>
            );
          })}
        </nav>
      </div>

      {/* User Profile Pill & Logout */}
      <div className="p-4 border-t border-dark-border">
        <div className="flex items-center justify-between p-3 rounded-xl bg-dark-card/50 border border-dark-border/50">
          <div className="flex items-center gap-3 overflow-hidden">
            <div className="w-9 h-9 rounded-full bg-brand-500/20 text-brand-500 font-semibold flex items-center justify-center border border-brand-500/30">
              {user?.full_name?.charAt(0) || 'U'}
            </div>
            <div className="truncate">
              <p className="text-xs font-semibold text-white truncate">{user?.full_name || 'Admin User'}</p>
              <p className="text-[10px] text-dark-muted capitalize">{user?.role || 'administrator'}</p>
            </div>
          </div>
          <button 
            onClick={logout}
            className="text-dark-muted hover:text-red-400 transition-colors p-1.5 rounded-lg hover:bg-red-500/10"
            title="Logout"
          >
            <LogOut className="w-4 h-4" />
          </button>
        </div>
      </div>
    </aside>
  );
};
