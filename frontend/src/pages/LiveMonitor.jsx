import React, { useState, useRef, useEffect } from 'react';
import { Camera, Radio, ShieldCheck, UserCheck, AlertOctagon, RefreshCw } from 'lucide-react';

export const LiveMonitor = () => {
  const [selectedClassroom, setSelectedClassroom] = useState('Hall 101');
  const [isStreaming, setIsStreaming] = useState(true);
  const [liveDetections, setLiveDetections] = useState([
    { id: '1', roll: 'CS2024001', name: 'Suryakumar R.', confidence: 0.94, liveness: 0.98, status: 'Verified Present', timestamp: '10:14:02 AM' },
    { id: '2', roll: 'CS2024045', name: 'Priya Sharma', confidence: 0.91, liveness: 0.95, status: 'Verified Present', timestamp: '10:14:10 AM' },
  ]);

  const videoRef = useRef(null);

  useEffect(() => {
    // Access local webcam for live classroom preview demonstration
    if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) {
      navigator.mediaDevices.getUserMedia({ video: true })
        .then((stream) => {
          if (videoRef.current) {
            videoRef.current.srcObject = stream;
          }
        })
        .catch((err) => {
          console.warn("Webcam fallback for RTSP stream", err);
        });
    }
  }, []);

  return (
    <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
      {/* Video Feed Monitor */}
      <div className="lg:col-span-2 space-y-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <select 
              value={selectedClassroom}
              onChange={(e) => setSelectedClassroom(e.target.value)}
              className="bg-dark-card border border-dark-border text-white text-xs font-semibold px-3 py-2 rounded-xl focus:outline-none focus:border-brand-500"
            >
              <option value="Hall 101">Hall 101 - Main Lecture RTSP</option>
              <option value="Lab 203">Lab 203 - Signal Proc RTSP</option>
            </select>
            <span className="flex items-center gap-1 text-xs text-emerald-400 font-semibold bg-emerald-500/10 border border-emerald-500/20 px-2.5 py-1 rounded-full">
              <Radio className="w-3.0 h-3.0 animate-ping" />
              Live 30 FPS Stream
            </span>
          </div>

          <button 
            onClick={() => setIsStreaming(!isStreaming)} 
            className="text-xs bg-dark-card border border-dark-border text-white px-3 py-1.5 rounded-xl hover:bg-dark-border transition-colors flex items-center gap-1.5"
          >
            <RefreshCw className="w-3.5 h-3.5" />
            {isStreaming ? 'Pause Camera' : 'Resume Camera'}
          </button>
        </div>

        {/* Video Canvas Container */}
        <div className="relative rounded-2xl overflow-hidden glass-card aspect-video border border-dark-border group bg-black">
          <video 
            ref={videoRef} 
            autoPlay 
            playsInline 
            muted 
            className="w-full h-full object-cover"
          />

          {/* HUD Overlay Canvas Bounding Boxes simulation */}
          <div className="absolute inset-0 pointer-events-none p-6 flex flex-col justify-between">
            <div className="flex items-start justify-between">
              <div className="bg-black/60 backdrop-blur-md px-3 py-1.5 rounded-xl border border-white/10 text-[10px] text-white font-mono space-y-0.5">
                <p>MODEL: YOLOv11-Face + ArcFace</p>
                <p>LIVENESS ENFORCED: 85%+</p>
              </div>
              <span className="bg-emerald-500 text-black text-[10px] font-bold px-2 py-0.5 rounded uppercase tracking-wider">
                ACTIVE AI INFERENCE
              </span>
            </div>

            {/* Simulated Bounding Box */}
            <div className="absolute top-1/3 left-1/3 w-36 h-36 border-2 border-emerald-400 rounded-lg shadow-[0_0_15px_rgba(52,211,153,0.5)] flex flex-col justify-between p-1 animate-pulse">
              <span className="bg-emerald-500 text-black font-bold text-[9px] px-1 rounded self-start">
                Suryakumar R. | 94% Match
              </span>
              <span className="bg-black/80 text-emerald-400 text-[8px] font-mono px-1 rounded self-end">
                LIVE: 98%
              </span>
            </div>
          </div>
        </div>
      </div>

      {/* Real-time Detections Feed */}
      <div className="space-y-4">
        <h3 className="text-base font-bold text-white flex items-center gap-2">
          <UserCheck className="w-5 h-5 text-emerald-400" />
          Real-time Attendance Feed
        </h3>

        <div className="space-y-3 max-h-[500px] overflow-y-auto pr-1">
          {liveDetections.map((det) => (
            <div key={det.id} className="glass-card p-4 rounded-xl border border-dark-border/80 flex items-center justify-between">
              <div className="flex items-center gap-3">
                <div className="w-10 h-10 rounded-full bg-brand-500/20 text-brand-400 flex items-center justify-center font-bold text-xs border border-brand-500/30">
                  {det.name.charAt(0)}
                </div>
                <div>
                  <h4 className="text-xs font-bold text-white">{det.name}</h4>
                  <p className="text-[10px] text-dark-muted font-mono">{det.roll}</p>
                </div>
              </div>

              <div className="text-right">
                <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                  {det.status}
                </span>
                <p className="text-[9px] text-dark-muted mt-1">{det.timestamp}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};
