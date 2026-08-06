import React, { useState, useEffect } from 'react';
import { Users, Camera, CheckCircle2, Clock, AlertTriangle, ArrowUpRight } from 'lucide-react';
import axios from 'axios';

export const Dashboard = ({ setActiveTab }) => {
  const [stats, setStats] = useState({
    totalStudents: 142,
    activeClassrooms: 4,
    todayAttendanceRate: 94.2,
    lateCount: 3,
  });

  const [activeSessions, setActiveSessions] = useState([
    { id: '1', course: 'CS301 - Deep Learning', room: 'Hall 101', teacher: 'Dr. Alan Turing', time: '10:00 AM - 11:30 AM', present: 38, total: 40 },
    { id: '2', course: 'EC204 - Digital Signal Proc', room: 'Lab 203', teacher: 'Prof. Claude Shannon', time: '11:30 AM - 01:00 PM', present: 28, total: 32 },
  ]);

  return (
    <div className="space-y-8">
      {/* Metric KPI Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <div className="glass-card p-6 rounded-2xl relative overflow-hidden group">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-xs text-dark-muted font-medium uppercase tracking-wider">Total Registered</p>
              <h3 className="text-3xl font-bold text-white mt-1">{stats.totalStudents}</h3>
            </div>
            <div className="w-12 h-12 rounded-xl bg-brand-500/10 text-brand-500 border border-brand-500/20 flex items-center justify-center">
              <Users className="w-6 h-6" />
            </div>
          </div>
          <div className="mt-4 flex items-center text-xs text-emerald-400 font-medium">
            <ArrowUpRight className="w-3.5 h-3.5 mr-1" />
            <span>12 new this week</span>
          </div>
        </div>

        <div className="glass-card p-6 rounded-2xl relative overflow-hidden group">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-xs text-dark-muted font-medium uppercase tracking-wider">Active RTSP Cameras</p>
              <h3 className="text-3xl font-bold text-white mt-1">{stats.activeClassrooms}</h3>
            </div>
            <div className="w-12 h-12 rounded-xl bg-indigo-500/10 text-indigo-400 border border-indigo-500/20 flex items-center justify-center">
              <Camera className="w-6 h-6" />
            </div>
          </div>
          <div className="mt-4 flex items-center text-xs text-emerald-400 font-medium">
            <span>All streams 30 FPS</span>
          </div>
        </div>

        <div className="glass-card p-6 rounded-2xl relative overflow-hidden group">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-xs text-dark-muted font-medium uppercase tracking-wider">Attendance Rate</p>
              <h3 className="text-3xl font-bold text-white mt-1">{stats.todayAttendanceRate}%</h3>
            </div>
            <div className="w-12 h-12 rounded-xl bg-emerald-500/10 text-emerald-400 border border-emerald-500/20 flex items-center justify-center">
              <CheckCircle2 className="w-6 h-6" />
            </div>
          </div>
          <div className="mt-4 flex items-center text-xs text-emerald-400 font-medium">
            <ArrowUpRight className="w-3.5 h-3.5 mr-1" />
            <span>+2.4% vs last week</span>
          </div>
        </div>

        <div className="glass-card p-6 rounded-2xl relative overflow-hidden group">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-xs text-dark-muted font-medium uppercase tracking-wider">Late Arrivals Today</p>
              <h3 className="text-3xl font-bold text-white mt-1">{stats.lateCount}</h3>
            </div>
            <div className="w-12 h-12 rounded-xl bg-amber-500/10 text-amber-400 border border-amber-500/20 flex items-center justify-center">
              <Clock className="w-6 h-6" />
            </div>
          </div>
          <div className="mt-4 flex items-center text-xs text-amber-400 font-medium">
            <span>After 15 min threshold</span>
          </div>
        </div>
      </div>

      {/* Active Classroom Streams Grid */}
      <div className="space-y-4">
        <div className="flex items-center justify-between">
          <h3 className="text-lg font-bold text-white">Live Classroom Sessions</h3>
          <button 
            onClick={() => setActiveTab('monitor')} 
            className="text-xs text-brand-500 hover:text-brand-400 font-medium flex items-center gap-1"
          >
            Open Live Camera HUD &rarr;
          </button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {activeSessions.map((session) => (
            <div key={session.id} className="glass-card p-6 rounded-2xl border border-dark-border hover:border-brand-500/50 transition-all">
              <div className="flex items-start justify-between">
                <div>
                  <span className="px-2.5 py-1 rounded-full text-[10px] font-bold bg-brand-500/20 text-brand-400 uppercase tracking-wider">
                    {session.room}
                  </span>
                  <h4 className="text-base font-bold text-white mt-2">{session.course}</h4>
                  <p className="text-xs text-dark-muted mt-1">Instructor: {session.teacher}</p>
                </div>
                <div className="text-right">
                  <span className="text-sm font-bold text-emerald-400">{session.present}/{session.total}</span>
                  <p className="text-[10px] text-dark-muted">Verified Present</p>
                </div>
              </div>

              {/* Attendance Progress bar */}
              <div className="mt-4">
                <div className="w-full h-2 bg-dark-card rounded-full overflow-hidden">
                  <div 
                    className="h-full bg-gradient-to-r from-brand-500 to-emerald-400 rounded-full"
                    style={{ width: `${(session.present / session.total) * 100}%` }}
                  ></div>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};
