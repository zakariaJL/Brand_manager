'use client';

import { useState } from 'react';

export default function CalendarPage() {
  const [currentMonth] = useState(new Date());

  // Generate calendar days for current month
  const year = currentMonth.getFullYear();
  const month = currentMonth.getMonth();
  const firstDay = new Date(year, month, 1).getDay();
  const daysInMonth = new Date(year, month + 1, 0).getDate();
  const days = Array.from({ length: 42 }, (_, i) => {
    const day = i - firstDay + 1;
    if (day < 1 || day > daysInMonth) return null;
    return day;
  });

  const monthName = currentMonth.toLocaleString('default', {
    month: 'long',
    year: 'numeric',
  });

  return (
    <div>
      <h2 className="text-2xl font-bold text-white mb-2">Content Calendar</h2>
      <p className="text-gray-400 mb-8">
        Plan and visualize your content schedule across platforms.
      </p>

      {/* Month Header */}
      <div className="flex items-center justify-between mb-6">
        <h3 className="text-xl font-semibold text-white">{monthName}</h3>
        <div className="flex gap-2">
          <button className="btn-secondary text-sm">← Prev</button>
          <button className="btn-secondary text-sm">Next →</button>
        </div>
      </div>

      {/* Calendar Grid */}
      <div className="card">
        <div className="grid grid-cols-7 gap-px bg-gray-800">
          {['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].map((d) => (
            <div key={d} className="bg-gray-900 p-3 text-center text-sm font-medium text-gray-400">
              {d}
            </div>
          ))}
          {days.map((day, i) => (
            <div
              key={i}
              className={`bg-gray-900 p-3 min-h-[100px] ${
                day ? 'hover:bg-gray-800/50 cursor-pointer' : ''
              }`}
            >
              {day && (
                <>
                  <span
                    className={`text-sm ${
                      day === new Date().getDate() &&
                      month === new Date().getMonth()
                        ? 'text-brand-400 font-bold'
                        : 'text-gray-400'
                    }`}
                  >
                    {day}
                  </span>
                  {/* Scheduled content dots would go here */}
                </>
              )}
            </div>
          ))}
        </div>
      </div>

      {/* Platform Legend */}
      <div className="flex gap-4 mt-4">
        {[
          { name: 'Instagram', color: 'bg-pink-500' },
          { name: 'TikTok', color: 'bg-cyan-500' },
          { name: 'LinkedIn', color: 'bg-blue-500' },
        ].map((p) => (
          <div key={p.name} className="flex items-center gap-2">
            <div className={`w-3 h-3 rounded-full ${p.color}`} />
            <span className="text-sm text-gray-400">{p.name}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
