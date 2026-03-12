'use client';

export default function Dashboard() {
  return (
    <div>
      <h2 className="text-2xl font-bold text-white mb-2">Dashboard</h2>
      <p className="text-gray-400 mb-8">Your content pipeline at a glance.</p>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
        {[
          { label: 'Ideas in Bank', value: '—', color: 'text-yellow-400' },
          { label: 'Scripts Ready', value: '—', color: 'text-green-400' },
          { label: 'Scheduled', value: '—', color: 'text-blue-400' },
          { label: 'Posted This Week', value: '—', color: 'text-purple-400' },
        ].map((stat) => (
          <div key={stat.label} className="card">
            <p className="text-sm text-gray-400">{stat.label}</p>
            <p className={`text-3xl font-bold mt-1 ${stat.color}`}>{stat.value}</p>
          </div>
        ))}
      </div>

      {/* Quick Actions */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8">
        <a href="/ideas" className="card hover:border-yellow-500/50 transition-colors cursor-pointer group">
          <div className="text-2xl mb-2">💡</div>
          <h3 className="font-semibold text-white group-hover:text-yellow-400 transition-colors">
            Quick Idea
          </h3>
          <p className="text-sm text-gray-400 mt-1">
            Drop a thought, get a full content concept
          </p>
        </a>

        <a href="/repurpose" className="card hover:border-blue-500/50 transition-colors cursor-pointer group">
          <div className="text-2xl mb-2">🔄</div>
          <h3 className="font-semibold text-white group-hover:text-blue-400 transition-colors">
            Repurpose Video
          </h3>
          <p className="text-sm text-gray-400 mt-1">
            Paste a link, get your version of the content
          </p>
        </a>

        <a href="/scripts" className="card hover:border-green-500/50 transition-colors cursor-pointer group">
          <div className="text-2xl mb-2">📝</div>
          <h3 className="font-semibold text-white group-hover:text-green-400 transition-colors">
            View Scripts
          </h3>
          <p className="text-sm text-gray-400 mt-1">
            Review, edit, and schedule your content
          </p>
        </a>
      </div>

      {/* Recent Activity */}
      <div className="card">
        <h3 className="font-semibold text-white mb-4">Recent Activity</h3>
        <div className="text-center py-8 text-gray-500">
          <p>No activity yet. Start by capturing an idea or repurposing a video!</p>
        </div>
      </div>
    </div>
  );
}
