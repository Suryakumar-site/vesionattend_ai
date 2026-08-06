import React, { useState } from 'react';
import { Download, Filter, CheckCircle2, Clock, XCircle, AlertCircle } from 'lucide-react';

export const AttendanceLogs = () => {
  const [logs, setLogs] = useState([
    { id: '1', name: 'Suryakumar R.', roll: 'CS2024001', course: 'CS301 Deep Learning', date: '2026-08-04', time: '10:14:02 AM', status: 'present', confidence: 0.94, liveness: 0.98 },
    { id: '2', name: 'Priya Sharma', roll: 'CS2024045', course: 'CS301 Deep Learning', date: '2026-08-04', time: '10:14:10 AM', status: 'present', confidence: 0.91, liveness: 0.95 },
    { id: '3', name: 'Rohan Verma', roll: 'EC2024012', course: 'CS301 Deep Learning', date: '2026-08-04', time: '10:22:15 AM', status: 'late', confidence: 0.88, liveness: 0.92 },
  ]);

  const toggleStatus = (id) => {
    setLogs(logs.map(log => {
      if (log.id === id) {
        const nextStatus = log.status === 'present' ? 'late' : log.status === 'late' ? 'absent' : 'present';
        return { ...log, status: nextStatus };
      }
      return log;
    }));
  };

  return (
    <div className="space-y-6">
      {/* Action Header */}
      <div className="flex items-center justify-between">
        <div>
          <h3 className="text-lg font-bold text-white">Attendance Verification Logs</h3>
          <p className="text-xs text-dark-muted">Automated face recognition logs with teacher override capabilities</p>
        </div>

        <div className="flex items-center gap-3">
          <button className="bg-dark-card border border-dark-border text-white text-xs px-3 py-2 rounded-xl flex items-center gap-2 hover:bg-dark-border transition-colors">
            <Filter className="w-4 h-4 text-dark-muted" />
            Filter Date
          </button>
          <button className="bg-gradient-to-r from-brand-600 to-indigo-600 hover:from-brand-500 hover:to-indigo-500 text-white font-medium text-xs px-4 py-2 rounded-xl shadow-lg glow-effect flex items-center gap-2">
            <Download className="w-4 h-4" />
            Export Excel / PDF
          </button>
        </div>
      </div>

      {/* Logs Table */}
      <div className="glass-card rounded-2xl overflow-hidden border border-dark-border">
        <table className="w-full text-left text-xs">
          <thead className="bg-dark-card/90 text-dark-muted uppercase text-[10px] tracking-wider border-b border-dark-border">
            <tr>
              <th className="px-6 py-4">Student Name</th>
              <th className="px-6 py-4">Course</th>
              <th className="px-6 py-4">Time Captured</th>
              <th className="px-6 py-4">AI Confidence</th>
              <th className="px-6 py-4">Liveness Score</th>
              <th className="px-6 py-4">Attendance Status</th>
              <th className="px-6 py-4 text-right">Manual Override</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-dark-border/50 text-white">
            {logs.map((log) => (
              <tr key={log.id} className="hover:bg-dark-card/40 transition-colors">
                <td className="px-6 py-4 font-semibold">
                  {log.name}
                  <span className="block text-[10px] text-dark-muted font-mono">{log.roll}</span>
                </td>
                <td className="px-6 py-4">{log.course}</td>
                <td className="px-6 py-4 text-dark-muted font-mono">{log.time}</td>
                <td className="px-6 py-4 font-mono text-emerald-400">{(log.confidence * 100).toFixed(0)}% Match</td>
                <td className="px-6 py-4 font-mono text-indigo-400">{(log.liveness * 100).toFixed(0)}% Live</td>
                <td className="px-6 py-4">
                  {log.status === 'present' && (
                    <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-[10px] font-bold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                      <CheckCircle2 className="w-3 h-3" />
                      Present
                    </span>
                  )}
                  {log.status === 'late' && (
                    <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-[10px] font-bold bg-amber-500/10 text-amber-400 border border-amber-500/20">
                      <Clock className="w-3 h-3" />
                      Late
                    </span>
                  )}
                  {log.status === 'absent' && (
                    <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-[10px] font-bold bg-red-500/10 text-red-400 border border-red-500/20">
                      <XCircle className="w-3 h-3" />
                      Absent
                    </span>
                  )}
                </td>
                <td className="px-6 py-4 text-right">
                  <button 
                    onClick={() => toggleStatus(log.id)}
                    className="text-[11px] text-dark-muted hover:text-white bg-dark-card border border-dark-border px-3 py-1 rounded-lg transition-colors"
                  >
                    Change Status
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};
