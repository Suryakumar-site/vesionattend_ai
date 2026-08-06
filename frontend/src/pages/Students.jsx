import React, { useState } from 'react';
import { Users, Plus, Upload, CheckCircle, Camera, Search } from 'lucide-react';

export const Students = () => {
  const [students, setStudents] = useState([
    { id: '1', name: 'Suryakumar R.', roll: 'CS2024001', department: 'Computer Science', semester: 6, section: 'A', faceEnrolled: true },
    { id: '2', name: 'Priya Sharma', roll: 'CS2024045', department: 'Computer Science', semester: 6, section: 'A', faceEnrolled: true },
    { id: '3', name: 'Rohan Verma', roll: 'EC2024012', department: 'Electronics', semester: 4, section: 'B', faceEnrolled: false },
  ]);

  const [showModal, setShowModal] = useState(false);
  const [selectedStudent, setSelectedStudent] = useState(null);

  const openFaceRegistration = (student) => {
    setSelectedStudent(student);
    setShowModal(true);
  };

  return (
    <div className="space-y-6">
      {/* Header Bar */}
      <div className="flex items-center justify-between">
        <div>
          <h3 className="text-lg font-bold text-white">Student Enrollment & Biometric Registry</h3>
          <p className="text-xs text-dark-muted">Manage enrolled students and register AI facial vector embeddings</p>
        </div>

        <button className="bg-gradient-to-r from-brand-600 to-indigo-600 hover:from-brand-500 hover:to-indigo-500 text-white font-medium text-xs px-4 py-2.5 rounded-xl shadow-lg glow-effect flex items-center gap-2">
          <Plus className="w-4 h-4" />
          Add New Student
        </button>
      </div>

      {/* Student Table */}
      <div className="glass-card rounded-2xl overflow-hidden border border-dark-border">
        <table className="w-full text-left text-xs">
          <thead className="bg-dark-card/90 text-dark-muted uppercase text-[10px] tracking-wider border-b border-dark-border">
            <tr>
              <th className="px-6 py-4">Student Name</th>
              <th className="px-6 py-4">Roll Number</th>
              <th className="px-6 py-4">Department</th>
              <th className="px-6 py-4">Sem / Sec</th>
              <th className="px-6 py-4">Face Biometric Status</th>
              <th className="px-6 py-4 text-right">Actions</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-dark-border/50 text-white">
            {students.map((std) => (
              <tr key={std.id} className="hover:bg-dark-card/40 transition-colors">
                <td className="px-6 py-4 font-semibold flex items-center gap-3">
                  <div className="w-8 h-8 rounded-full bg-brand-500/20 text-brand-400 font-bold flex items-center justify-center border border-brand-500/30">
                    {std.name.charAt(0)}
                  </div>
                  {std.name}
                </td>
                <td className="px-6 py-4 font-mono text-dark-muted">{std.roll}</td>
                <td className="px-6 py-4">{std.department}</td>
                <td className="px-6 py-4">Sem {std.semester} ({std.section})</td>
                <td className="px-6 py-4">
                  {std.faceEnrolled ? (
                    <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-[10px] font-bold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                      <CheckCircle className="w-3 h-3" />
                      512-d Vector Indexed
                    </span>
                  ) : (
                    <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-[10px] font-bold bg-amber-500/10 text-amber-400 border border-amber-500/20">
                      Pending Enrollment
                    </span>
                  )}
                </td>
                <td className="px-6 py-4 text-right">
                  <button 
                    onClick={() => openFaceRegistration(std)}
                    className="text-xs text-brand-400 hover:text-brand-300 bg-brand-500/10 border border-brand-500/20 px-3 py-1.5 rounded-lg transition-colors flex items-center gap-1 ml-auto"
                  >
                    <Camera className="w-3.5 h-3.5" />
                    Register Face
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Face Registration Modal */}
      {showModal && selectedStudent && (
        <div className="fixed inset-0 bg-black/70 backdrop-blur-md flex items-center justify-center p-4 z-50">
          <div className="glass-card max-w-md w-full p-6 rounded-2xl border border-dark-border space-y-6">
            <div className="flex items-center justify-between border-b border-dark-border pb-4">
              <h3 className="font-bold text-white text-base">Face Vector Enrollment</h3>
              <button onClick={() => setShowModal(false)} className="text-dark-muted hover:text-white">✕</button>
            </div>

            <div className="space-y-4">
              <div className="bg-dark-card/60 p-4 rounded-xl border border-dark-border text-xs">
                <p className="text-white font-semibold">{selectedStudent.name}</p>
                <p className="text-dark-muted font-mono">{selectedStudent.roll}</p>
              </div>

              <div className="border-2 border-dashed border-dark-border rounded-xl p-8 text-center hover:border-brand-500 transition-colors cursor-pointer bg-dark-card/30">
                <Upload className="w-8 h-8 text-brand-400 mx-auto mb-2" />
                <p className="text-xs text-white font-semibold">Upload Photo for ArcFace Embedding</p>
                <p className="text-[10px] text-dark-muted mt-1">PNG or JPG clear front-facing portrait</p>
              </div>
            </div>

            <div className="flex items-center justify-end gap-3 pt-2">
              <button onClick={() => setShowModal(false)} className="px-4 py-2 text-xs font-semibold text-dark-muted hover:text-white">
                Cancel
              </button>
              <button 
                onClick={() => {
                  alert(`Face successfully registered and indexed into FAISS for ${selectedStudent.name}`);
                  setShowModal(false);
                }} 
                className="px-4 py-2 text-xs font-semibold bg-brand-600 hover:bg-brand-500 text-white rounded-xl shadow-lg glow-effect"
              >
                Extract & Index Embedding
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
