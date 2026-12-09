import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { presentationsAPI, progressAPI } from '../services/api';
import Navbar from '../components/Navbar';
import { Mic, Plus, TrendingUp, FileText, Star, ChevronRight, Clock } from 'lucide-react';

function StatCard({ icon: Icon, label, value, color }) {
  return (
    <div className="bg-white rounded-2xl border border-slate-200 p-6 flex items-center gap-4 shadow-sm">
      <div className={`w-12 h-12 rounded-xl flex items-center justify-center ${color}`}>
        <Icon className="w-6 h-6 text-white" />
      </div>
      <div>
        <p className="text-slate-500 text-sm">{label}</p>
        <p className="text-2xl font-bold text-slate-800">{value}</p>
      </div>
    </div>
  );
}

export default function Dashboard() {
  const { user } = useAuth();
  const [presentations, setPresentations] = useState([]);
  const [progress, setProgress] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [presRes, progRes] = await Promise.all([
          presentationsAPI.getAll(),
          progressAPI.get(),
        ]);
        setPresentations(presRes.data.slice(0, 5)); // Show latest 5
        setProgress(progRes.data);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  const getScoreColor = (score) => {
    if (score >= 80) return 'text-green-600';
    if (score >= 60) return 'text-yellow-600';
    return 'text-red-500';
  };

  return (
    <div className="min-h-screen bg-slate-50">
      <Navbar />
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Welcome Banner */}
        <div className="bg-gradient-to-r from-indigo-600 to-purple-600 rounded-2xl p-8 mb-8 text-white">
          <h1 className="text-2xl font-bold mb-1">Welcome back, {user?.name}! 👋</h1>
          <p className="text-indigo-200">Ready to practice your next presentation?</p>
          <Link
            to="/new"
            className="inline-flex items-center gap-2 bg-white text-indigo-600 hover:bg-indigo-50 px-5 py-2.5 rounded-xl font-semibold mt-4 transition-colors"
          >
            <Plus className="w-4 h-4" />
            New Analysis
          </Link>
        </div>

        {/* Stats */}
        {loading ? (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
            {[...Array(4)].map((_, i) => (
              <div key={i} className="bg-white rounded-2xl border border-slate-200 p-6 h-24 animate-pulse bg-slate-100" />
            ))}
          </div>
        ) : (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
            <StatCard icon={FileText} label="Total Sessions" value={progress?.total_presentations ?? 0} color="bg-indigo-500" />
            <StatCard icon={Star} label="Latest Score" value={progress?.latest_score ? `${progress.latest_score}/100` : '—'} color="bg-purple-500" />
            <StatCard icon={TrendingUp} label="Average Score" value={progress?.average_score ? `${progress.average_score}/100` : '—'} color="bg-blue-500" />
            <StatCard icon={Mic} label="Avg Speed (WPM)" value={progress?.average_wpm ?? '—'} color="bg-teal-500" />
          </div>
        )}

        {/* Recent Presentations */}
        <div className="bg-white rounded-2xl border border-slate-200 shadow-sm">
          <div className="flex justify-between items-center p-6 border-b border-slate-100">
            <h2 className="text-lg font-bold text-slate-800">Recent Presentations</h2>
            <Link to="/history" className="text-indigo-600 text-sm font-medium hover:text-indigo-700 flex items-center gap-1">
              View All <ChevronRight className="w-4 h-4" />
            </Link>
          </div>

          {loading ? (
            <div className="p-6 space-y-3">
              {[...Array(3)].map((_, i) => (
                <div key={i} className="h-14 bg-slate-100 rounded-xl animate-pulse" />
              ))}
            </div>
          ) : presentations.length === 0 ? (
            <div className="p-12 text-center">
              <Mic className="w-12 h-12 text-slate-300 mx-auto mb-3" />
              <p className="text-slate-500 mb-4">No presentations yet. Upload your first one!</p>
              <Link to="/new" className="inline-flex items-center gap-2 bg-indigo-600 hover:bg-indigo-700 text-white px-5 py-2.5 rounded-xl font-medium transition-colors">
                <Plus className="w-4 h-4" /> Start Now
              </Link>
            </div>
          ) : (
            <div className="divide-y divide-slate-100">
              {presentations.map((p) => (
                <Link
                  key={p.id}
                  to={`/presentation/${p.id}`}
                  className="flex items-center justify-between p-5 hover:bg-slate-50 transition-colors group"
                >
                  <div className="flex items-center gap-3">
                    <div className="w-9 h-9 bg-indigo-100 rounded-lg flex items-center justify-center">
                      <FileText className="w-4 h-4 text-indigo-600" />
                    </div>
                    <div>
                      <p className="font-medium text-slate-800 group-hover:text-indigo-600 transition-colors">{p.title}</p>
                      <p className="text-xs text-slate-400 flex items-center gap-1 mt-0.5">
                        <Clock className="w-3 h-3" />
                        {new Date(p.created_at).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })}
                      </p>
                    </div>
                  </div>
                  <ChevronRight className="w-4 h-4 text-slate-400 group-hover:text-indigo-500" />
                </Link>
              ))}
            </div>
          )}
        </div>
      </main>
    </div>
  );
}
