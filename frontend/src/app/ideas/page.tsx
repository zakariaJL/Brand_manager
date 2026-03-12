'use client';

import { useState } from 'react';

export default function IdeasPage() {
  const [newIdea, setNewIdea] = useState('');
  const [ideas, setIdeas] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newIdea.trim()) return;

    setLoading(true);
    try {
      const res = await fetch('/api/v1/ideas', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ raw_text: newIdea, auto_expand: true }),
      });
      const data = await res.json();
      setIdeas((prev) => [data, ...prev]);
      setNewIdea('');
    } catch (err) {
      console.error('Failed to create idea:', err);
    }
    setLoading(false);
  };

  return (
    <div>
      <h2 className="text-2xl font-bold text-white mb-2">Idea Spark</h2>
      <p className="text-gray-400 mb-8">
        Drop any thought — even a single sentence — and AI will expand it into a full content concept.
      </p>

      {/* Quick Input */}
      <form onSubmit={handleSubmit} className="mb-8">
        <div className="card">
          <textarea
            value={newIdea}
            onChange={(e) => setNewIdea(e.target.value)}
            placeholder="Type any idea... 'discipline is not about willpower, it's about environment design' or even just 'morning routines science'"
            className="input w-full h-32 resize-none mb-4"
          />
          <div className="flex items-center justify-between">
            <p className="text-xs text-gray-500">
              AI will auto-expand this into hooks, key points, and a science tie-in
            </p>
            <button
              type="submit"
              disabled={loading || !newIdea.trim()}
              className="btn-primary disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {loading ? 'Expanding...' : 'Spark It ⚡'}
            </button>
          </div>
        </div>
      </form>

      {/* Ideas List */}
      <div className="space-y-4">
        {ideas.map((idea) => (
          <div key={idea.id} className="card">
            <div className="flex items-start justify-between mb-3">
              <div>
                <span className="badge bg-yellow-900/50 text-yellow-300">
                  {idea.category || 'uncategorized'}
                </span>
                <span className="badge bg-gray-800 text-gray-300 ml-2">
                  {idea.source}
                </span>
              </div>
              <span className="badge bg-blue-900/50 text-blue-300">{idea.status}</span>
            </div>

            <p className="text-white font-medium mb-2">"{idea.raw_text}"</p>

            {idea.expanded_concept && (
              <div className="bg-gray-800/50 rounded-lg p-4 mt-3">
                <p className="text-sm text-gray-300">{idea.expanded_concept}</p>
              </div>
            )}

            <div className="flex gap-2 mt-4">
              <button
                onClick={() => {
                  fetch(`/api/v1/ideas/${idea.id}/generate-scripts`, { method: 'POST' });
                }}
                className="btn-primary text-sm"
              >
                Generate Scripts
              </button>
              <button className="btn-secondary text-sm">Edit</button>
            </div>
          </div>
        ))}

        {ideas.length === 0 && (
          <div className="text-center py-12 text-gray-500">
            <p className="text-4xl mb-4">💡</p>
            <p>No ideas yet. Type something above and hit "Spark It"!</p>
          </div>
        )}
      </div>
    </div>
  );
}
