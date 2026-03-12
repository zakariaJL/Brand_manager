'use client';

import { useState } from 'react';

const platformColors: Record<string, string> = {
  instagram: 'bg-pink-900/50 text-pink-300',
  tiktok: 'bg-cyan-900/50 text-cyan-300',
  linkedin: 'bg-blue-900/50 text-blue-300',
  youtube: 'bg-red-900/50 text-red-300',
};

const statusColors: Record<string, string> = {
  scripted: 'bg-green-900/50 text-green-300',
  reviewing: 'bg-yellow-900/50 text-yellow-300',
  scheduled: 'bg-blue-900/50 text-blue-300',
  posted: 'bg-purple-900/50 text-purple-300',
};

export default function ScriptsPage() {
  const [filter, setFilter] = useState('all');
  const [scripts] = useState<any[]>([]);

  return (
    <div>
      <h2 className="text-2xl font-bold text-white mb-2">Scripts</h2>
      <p className="text-gray-400 mb-8">
        Review, edit, and manage your generated scripts across all platforms.
      </p>

      {/* Filters */}
      <div className="flex gap-2 mb-6">
        {['all', 'instagram', 'tiktok', 'linkedin'].map((p) => (
          <button
            key={p}
            onClick={() => setFilter(p)}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
              filter === p
                ? 'bg-brand-600 text-white'
                : 'bg-gray-800 text-gray-400 hover:bg-gray-700'
            }`}
          >
            {p === 'all' ? 'All' : p.charAt(0).toUpperCase() + p.slice(1)}
          </button>
        ))}
      </div>

      {/* Scripts Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        {scripts.map((script) => (
          <div key={script.id} className="card">
            <div className="flex items-center justify-between mb-3">
              <span className={`badge ${platformColors[script.platform] || ''}`}>
                {script.platform}
              </span>
              <span className={`badge ${statusColors[script.status] || ''}`}>
                {script.status}
              </span>
            </div>
            <h3 className="font-semibold text-white mb-2">{script.title}</h3>
            <div className="bg-gray-800/50 rounded-lg p-3 mb-3">
              <p className="text-sm text-yellow-300 font-medium">Hook:</p>
              <p className="text-sm text-gray-300">{script.hook}</p>
            </div>
            <p className="text-sm text-gray-400 line-clamp-3">{script.body}</p>
            <div className="flex items-center justify-between mt-4">
              <span className="text-xs text-gray-500">
                {script.estimated_duration}s
              </span>
              <div className="flex gap-2">
                <button className="btn-secondary text-sm">Edit</button>
                <button className="btn-primary text-sm">Schedule</button>
              </div>
            </div>
          </div>
        ))}
      </div>

      {scripts.length === 0 && (
        <div className="card text-center py-12">
          <p className="text-4xl mb-4">📝</p>
          <p className="text-gray-500">No scripts yet. Generate some from your ideas!</p>
          <a href="/ideas" className="btn-primary inline-block mt-4">
            Go to Ideas
          </a>
        </div>
      )}
    </div>
  );
}
