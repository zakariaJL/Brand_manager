'use client';

import { useState } from 'react';

export default function SettingsPage() {
  const [voice, setVoice] = useState({
    tone_description:
      'Motivational, science-backed, direct. Like a smart friend giving you the truth.',
    vocabulary_notes:
      "Simple, powerful words. No corporate jargon. Use 'you' a lot. Short sentences for impact.",
    target_audience:
      'Young adults (18-35) who want to improve themselves but are tired of generic advice.',
    content_pillars: [
      'discipline',
      'psychology',
      'science-backed habits',
      'entrepreneurship',
      'build in public',
    ],
    hooks_style:
      "Start with a surprising fact, a bold claim, or a question that challenges common thinking.",
    cta_style:
      "Direct but conversational. 'Follow for more science-backed strategies' or 'Save this for when you need it'",
  });

  const handleSave = async () => {
    try {
      await fetch('/api/v1/brand-voice', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(voice),
      });
      alert('Brand voice updated!');
    } catch (err) {
      console.error('Failed to save:', err);
    }
  };

  return (
    <div className="max-w-3xl">
      <h2 className="text-2xl font-bold text-white mb-2">Brand Voice Settings</h2>
      <p className="text-gray-400 mb-8">
        Configure your personal brand voice. This is fed to AI so every piece of content sounds like YOU.
      </p>

      <div className="space-y-6">
        {/* Tone */}
        <div className="card">
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Tone & Style
          </label>
          <textarea
            value={voice.tone_description}
            onChange={(e) => setVoice({ ...voice, tone_description: e.target.value })}
            className="input w-full h-24 resize-none"
            placeholder="Describe your tone..."
          />
        </div>

        {/* Target Audience */}
        <div className="card">
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Target Audience
          </label>
          <textarea
            value={voice.target_audience}
            onChange={(e) => setVoice({ ...voice, target_audience: e.target.value })}
            className="input w-full h-20 resize-none"
            placeholder="Who are you talking to?"
          />
        </div>

        {/* Content Pillars */}
        <div className="card">
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Content Pillars (comma-separated)
          </label>
          <input
            value={voice.content_pillars.join(', ')}
            onChange={(e) =>
              setVoice({
                ...voice,
                content_pillars: e.target.value.split(',').map((s) => s.trim()),
              })
            }
            className="input w-full"
            placeholder="discipline, psychology, business..."
          />
        </div>

        {/* Hooks Style */}
        <div className="card">
          <label className="block text-sm font-medium text-gray-300 mb-2">
            How You Open Videos (Hook Style)
          </label>
          <textarea
            value={voice.hooks_style}
            onChange={(e) => setVoice({ ...voice, hooks_style: e.target.value })}
            className="input w-full h-20 resize-none"
            placeholder="How do you typically start your content?"
          />
        </div>

        {/* CTA Style */}
        <div className="card">
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Call-to-Action Style
          </label>
          <textarea
            value={voice.cta_style}
            onChange={(e) => setVoice({ ...voice, cta_style: e.target.value })}
            className="input w-full h-20 resize-none"
            placeholder="How do you close your content?"
          />
        </div>

        {/* Vocabulary */}
        <div className="card">
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Vocabulary Notes
          </label>
          <textarea
            value={voice.vocabulary_notes}
            onChange={(e) => setVoice({ ...voice, vocabulary_notes: e.target.value })}
            className="input w-full h-24 resize-none"
            placeholder="Words you use, words you avoid, how you talk..."
          />
        </div>

        <button onClick={handleSave} className="btn-primary w-full py-3">
          Save Brand Voice
        </button>
      </div>
    </div>
  );
}
