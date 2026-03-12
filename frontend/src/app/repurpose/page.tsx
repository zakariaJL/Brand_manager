'use client';

import { useState } from 'react';

export default function RepurposePage() {
  const [url, setUrl] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<any>(null);
  const [error, setError] = useState('');

  const handleRepurpose = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!url.trim()) return;

    setLoading(true);
    setError('');
    setResult(null);

    try {
      const res = await fetch('/api/v1/repurpose', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ url, auto_generate_scripts: true }),
      });

      if (!res.ok) {
        const err = await res.json();
        setError(err.detail || 'Failed to process video');
        return;
      }

      const data = await res.json();
      setResult(data);
    } catch (err) {
      setError('Failed to connect to the server');
    }
    setLoading(false);
  };

  return (
    <div>
      <h2 className="text-2xl font-bold text-white mb-2">Video Repurposer</h2>
      <p className="text-gray-400 mb-8">
        Paste a video link. AI extracts the key ideas and rewrites them in YOUR voice and style.
        Not copying — being inspired and making it yours.
      </p>

      {/* URL Input */}
      <form onSubmit={handleRepurpose} className="mb-8">
        <div className="card">
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Video URL
          </label>
          <div className="flex gap-3">
            <input
              type="url"
              value={url}
              onChange={(e) => setUrl(e.target.value)}
              placeholder="https://youtube.com/watch?v=... or any video URL"
              className="input flex-1"
            />
            <button
              type="submit"
              disabled={loading || !url.trim()}
              className="btn-primary whitespace-nowrap disabled:opacity-50"
            >
              {loading ? 'Processing...' : 'Repurpose 🔄'}
            </button>
          </div>
          <p className="text-xs text-gray-500 mt-2">
            Supports YouTube, TikTok, Instagram Reels, Twitter/X videos
          </p>
        </div>
      </form>

      {/* Loading State */}
      {loading && (
        <div className="card text-center py-12">
          <div className="animate-pulse">
            <p className="text-2xl mb-4">🎬</p>
            <p className="text-gray-300">Extracting transcript and generating your version...</p>
            <p className="text-sm text-gray-500 mt-2">This may take 15-30 seconds</p>
          </div>
        </div>
      )}

      {/* Error */}
      {error && (
        <div className="card border-red-900/50 bg-red-950/20 mb-6">
          <p className="text-red-400">{error}</p>
        </div>
      )}

      {/* Results */}
      {result && (
        <div className="space-y-6">
          {/* Source Info */}
          <div className="card">
            <h3 className="font-semibold text-white mb-2">Source</h3>
            <p className="text-gray-300">{result.source_title}</p>
            <p className="text-sm text-gray-500">{result.source_channel}</p>
          </div>

          {/* Key Ideas Extracted */}
          <div className="card">
            <h3 className="font-semibold text-white mb-4">Key Ideas Extracted</h3>
            <div className="space-y-2">
              {(result.key_ideas || []).map((idea: string, i: number) => (
                <div key={i} className="flex items-start gap-3">
                  <span className="text-brand-400 font-bold">{i + 1}.</span>
                  <p className="text-gray-300">{idea}</p>
                </div>
              ))}
            </div>
          </div>

          {/* Repurposed Concepts */}
          {(result.repurposed_concepts || []).map((concept: any, i: number) => (
            <div key={i} className="card border-brand-800/30">
              <div className="flex items-center gap-2 mb-3">
                <span className="badge bg-brand-900/50 text-brand-300">
                  Your Version #{i + 1}
                </span>
              </div>
              <h4 className="text-white font-medium mb-2">{concept.your_angle}</h4>
              <p className="text-sm text-gray-400 mb-3">
                Hook: <span className="text-gray-200">{concept.hook}</span>
              </p>
              {concept.science_tie_in && (
                <p className="text-sm text-green-400/80">
                  Science tie-in: {concept.science_tie_in}
                </p>
              )}
              <div className="flex gap-2 mt-4">
                <button className="btn-primary text-sm">Generate Full Script</button>
                <button className="btn-secondary text-sm">Save as Idea</button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
