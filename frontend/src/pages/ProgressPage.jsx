import { useEffect, useState } from 'react';
import { progressAPI } from '../services/api';
import Navbar from '../components/Navbar';
import toast from 'react-hot-toast';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip,
  ResponsiveContainer, BarChart, Bar, Legend
} from 'recharts';
import { TrendingUp, Star, Mic, AlertCircle } from 'lucide-react';

function StatBadge({ label, value, icon: Icon, color }) {
  const colors = {
    indigo: 'bg-indigo-50 text-indigo-700 border-indigo-200',
    green:  'bg-green-50 text-green-700 border-green-200',
    amber:  'bg-amber-50 text-amber-700 border-amber-200',
    purple: 'bg-purple-50 text-purple-700 border-purple-200',
  };
  return (
    <div className={`flex items-center gap-3 border rounded-2xl px-5 py-4 ${colors[color]}`}>
      <Icon className="w-5 h-5 shrink-0" />
      <div>
        <p className="text-xs font-medium opacity-70">{label}</p>
        <p className="text-xl font-bold">{value}</p>
      </div>
    </div>
  );
}

export default function ProgressPage() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    progressAPI.get()
      .then(res => setData(res.data))
      .catch(() => toast.error('Could not load progress data.'))
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen bg-slate-50">
        <Navbar />
        <div className="flex items-center justify-center h-64">
          <div className="w-10 h-10 border-4 border-indigo-500 border-t-transparent rounded-full animate-spin" />
        </div>
      </div>
    );
  }

  const chartData = data?.progress_data?.map((p, i) => ({
    name: `#${i + 1}`,
    title: p.title,
    Score: p.communication_score,
    WPM: p.words_per_minute,
    Fillers: p.filler_word_count,
  })) ?? [];

  return (
    <div className="min-h-screen bg-slate-50">
      <Navbar />
      <main className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="mb-6">
          <h1 className="text-2xl font-bold text-slate-800">Your Progress</h1>
          <p className="text-slate-500 mt-1">Track how your communication skills improve over time.</p>
        </div>

        {/* Improvement Banner */}
        {data?.improvement_text && (
          <div className="bg-gradient-to-r from-indigo-600 to-purple-600 text-white rounded-2xl p-5 mb-6 flex items-center gap-3">
            <TrendingUp className="w-6 h-6 shrink-0" />
            <p className="font-medium">{data.improvement_text}</p>
          </div>
        )}

        {/* Stats Row */}
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
          <StatBadge label="Sessions Analyzed" value={data?.analyzed_presentations ?? 0} icon={Star} color="indigo" />
          <StatBadge label="Latest Score" value={data?.latest_score ? `${data.latest_score}/100` : '—'} icon={TrendingUp} color="green" />
          <StatBadge label="Average Score" value={data?.average_score ? `${data.average_score}/100` : '—'} icon={Star} color="purple" />
          <StatBadge label="Avg Filler Words" value={data?.average_filler_count ?? '—'} icon={AlertCircle} color="amber" />
        </div>

        {chartData.length === 0 ? (
          <div className="bg-white rounded-2xl border border-slate-200 p-12 text-center shadow-sm">
            <TrendingUp className="w-12 h-12 text-slate-300 mx-auto mb-3" />
            <p className="text-slate-500">No analyzed presentations yet.</p>
            <p className="text-slate-400 text-sm mt-1">Upload and analyze a presentation to see your progress charts.</p>
          </div>
        ) : (
          <div className="space-y-6">
            {/* Score over time */}
            <div className="bg-white rounded-2xl border border-slate-200 p-6 shadow-sm">
              <h2 className="font-bold text-slate-800 mb-1">Communication Score Over Time</h2>
              <p className="text-slate-400 text-sm mb-4">Higher is better. Ideal: 70+</p>
              <ResponsiveContainer width="100%" height={250}>
                <LineChart data={chartData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
                  <XAxis dataKey="name" tick={{ fontSize: 12, fill: '#94a3b8' }} />
                  <YAxis domain={[0, 100]} tick={{ fontSize: 12, fill: '#94a3b8' }} />
                  <Tooltip
                    contentStyle={{ background: '#1e293b', border: 'none', borderRadius: '10px', color: '#f8fafc' }}
                    formatter={(val, name) => [`${val}`, name]}
                    labelFormatter={(label, payload) => payload?.[0]?.payload?.title ?? label}
                  />
                  <Line type="monotone" dataKey="Score" stroke="#6366f1" strokeWidth={3} dot={{ fill: '#6366f1', r: 5 }} activeDot={{ r: 7 }} />
                </LineChart>
              </ResponsiveContainer>
            </div>

            {/* WPM + Fillers bar chart */}
            <div className="bg-white rounded-2xl border border-slate-200 p-6 shadow-sm">
              <h2 className="font-bold text-slate-800 mb-1">Speaking Speed & Filler Words</h2>
              <p className="text-slate-400 text-sm mb-4">Ideal WPM: 120-160 · Fewer fillers = better</p>
              <ResponsiveContainer width="100%" height={250}>
                <BarChart data={chartData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
                  <XAxis dataKey="name" tick={{ fontSize: 12, fill: '#94a3b8' }} />
                  <YAxis tick={{ fontSize: 12, fill: '#94a3b8' }} />
                  <Tooltip
                    contentStyle={{ background: '#1e293b', border: 'none', borderRadius: '10px', color: '#f8fafc' }}
                    labelFormatter={(label, payload) => payload?.[0]?.payload?.title ?? label}
                  />
                  <Legend />
                  <Bar dataKey="WPM" fill="#6366f1" radius={[4, 4, 0, 0]} />
                  <Bar dataKey="Fillers" fill="#f59e0b" radius={[4, 4, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}
