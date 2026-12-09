import { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { presentationsAPI, analysisAPI } from '../services/api';
import Navbar from '../components/Navbar';
import toast from 'react-hot-toast';
import {
  Zap, Mic, AlertCircle, CheckCircle, BarChart2,
  Clock, Volume2, MessageSquare, ChevronLeft, RefreshCw
} from 'lucide-react';

function ScoreRing({ score }) {
  const color = score >= 80 ? '#22c55e' : score >= 60 ? '#f59e0b' : '#ef4444';
  const label = score >= 80 ? 'Excellent' : score >= 60 ? 'Good' : score >= 40 ? 'Fair' : 'Needs Work';
  return (
    <div className="flex flex-col items-center">
      <div className="relative w-36 h-36">
        <svg viewBox="0 0 120 120" className="w-full h-full -rotate-90">
          <circle cx="60" cy="60" r="50" fill="none" stroke="#e2e8f0" strokeWidth="10" />
          <circle
            cx="60" cy="60" r="50" fill="none" stroke={color} strokeWidth="10"
            strokeDasharray={`${2 * Math.PI * 50}`}
            strokeDashoffset={`${2 * Math.PI * 50 * (1 - score / 100)}`}
            strokeLinecap="round"
            style={{ transition: 'stroke-dashoffset 1s ease' }}
          />
        </svg>
        <div className="absolute inset-0 flex flex-col items-center justify-center">
          <span className="text-3xl font-bold text-slate-800">{score}</span>
          <span className="text-xs text-slate-500">/100</span>
        </div>
      </div>
      <span className="font-semibold mt-2" style={{ color }}>{label}</span>
    </div>
  );
}

function MetricCard({ icon: Icon, label, value, sub, color = 'indigo' }) {
  const colors = {
    indigo: 'bg-indigo-50 text-indigo-600',
    green: 'bg-green-50 text-green-600',
    amber: 'bg-amber-50 text-amber-600',
    red: 'bg-red-50 text-red-600',
    purple: 'bg-purple-50 text-purple-600',
  };
  return (
    <div className="bg-white rounded-2xl border border-slate-200 p-5 shadow-sm">
      <div className={`w-9 h-9 rounded-lg flex items-center justify-center mb-3 ${colors[color]}`}>
        <Icon className="w-5 h-5" />
      </div>
      <p className="text-slate-500 text-sm">{label}</p>
      <p className="text-2xl font-bold text-slate-800 mt-0.5">{value}</p>
      {sub && <p className="text-xs text-slate-400 mt-0.5">{sub}</p>}
    </div>
  );
}

export default function PresentationDetail() {
  const { id } = useParams();
  const [presentation, setPresentation] = useState(null);
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(true);
  const [analyzing, setAnalyzing] = useState(false);

  useEffect(() => {
    const load = async () => {
      try {
        const presRes = await presentationsAPI.getById(id);
        setPresentation(presRes.data);
        try {
          const anaRes = await analysisAPI.get(id);
          setAnalysis(anaRes.data);
        } catch {
          // No analysis yet — that's ok
        }
      } catch {
        toast.error('Could not load presentation.');
      } finally {
        setLoading(false);
      }
    };
    load();
  }, [id]);

  const runAnalysis = async () => {
    setAnalyzing(true);
    toast('Analysis started. This may take 1-3 minutes...', { icon: '🤖' });
    try {
      const res = await analysisAPI.run(id);
      setAnalysis(res.data);
      toast.success('Analysis complete!');
    } catch (err) {
      toast.error(err.response?.data?.detail || 'Analysis failed. Please try again.');
    } finally {
      setAnalyzing(false);
    }
  };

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

  return (
    <div className="min-h-screen bg-slate-50">
      <Navbar />
      <main className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Back + Title */}
        <Link to="/history" className="inline-flex items-center gap-1 text-slate-500 hover:text-slate-700 text-sm mb-4 transition-colors">
          <ChevronLeft className="w-4 h-4" /> Back to History
        </Link>
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 mb-6">
          <div>
            <h1 className="text-2xl font-bold text-slate-800">{presentation?.title}</h1>
            <p className="text-slate-400 text-sm mt-1">
              {new Date(presentation?.created_at).toLocaleDateString('en-US', {
                weekday: 'long', year: 'numeric', month: 'long', day: 'numeric',
              })}
              {presentation?.duration && ` · ${Math.round(presentation.duration)} seconds`}
            </p>
          </div>
          <button
            onClick={runAnalysis}
            disabled={analyzing}
            className="inline-flex items-center gap-2 bg-indigo-600 hover:bg-indigo-700 disabled:bg-indigo-400 text-white px-5 py-2.5 rounded-xl font-medium transition-colors"
          >
            {analyzing
              ? <><div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" /> Analyzing...</>
              : <><RefreshCw className="w-4 h-4" /> {analysis ? 'Re-analyze' : 'Run Analysis'}</>
            }
          </button>
        </div>

        {!analysis && !analyzing && (
          <div className="bg-amber-50 border border-amber-200 rounded-2xl p-6 text-center mb-6">
            <Zap className="w-8 h-8 text-amber-500 mx-auto mb-2" />
            <p className="font-semibold text-amber-800">No analysis yet</p>
            <p className="text-amber-600 text-sm mt-1">Click "Run Analysis" to get your AI feedback.</p>
          </div>
        )}

        {analyzing && (
          <div className="bg-indigo-50 border border-indigo-200 rounded-2xl p-8 text-center mb-6">
            <div className="w-12 h-12 border-4 border-indigo-500 border-t-transparent rounded-full animate-spin mx-auto mb-4" />
            <p className="font-semibold text-indigo-800">AI is analyzing your presentation...</p>
            <p className="text-indigo-500 text-sm mt-1">Transcribing audio → Detecting patterns → Generating feedback</p>
          </div>
        )}

        {analysis && (
          <>
            {/* Score + Metrics */}
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-6">
              <div className="bg-white rounded-2xl border border-slate-200 p-6 shadow-sm flex flex-col items-center justify-center">
                <p className="text-sm font-semibold text-slate-500 mb-4">Communication Score</p>
                <ScoreRing score={analysis.communication_score} />
                <p className="text-xs text-slate-400 text-center mt-3 italic">
                  Estimated performance indicator based on measurable patterns.
                </p>
              </div>
              <div className="lg:col-span-2 grid grid-cols-2 gap-4">
                <MetricCard icon={Mic} label="Speaking Speed" value={`${analysis.words_per_minute} WPM`} sub={analysis.speed_category} color="indigo" />
                <MetricCard icon={Volume2} label="Total Words" value={analysis.total_words} sub="words spoken" color="purple" />
                <MetricCard icon={AlertCircle} label="Filler Words" value={analysis.filler_word_count} sub="detected" color={analysis.filler_word_count > 10 ? 'red' : 'amber'} />
                <MetricCard icon={Clock} label="Long Pauses" value={analysis.pause_count} sub={`avg ${analysis.average_pause_duration}s each`} color="green" />
              </div>
            </div>

            {/* Filler Words Detail */}
            {analysis.filler_word_details && Object.keys(analysis.filler_word_details).length > 0 && (
              <div className="bg-white rounded-2xl border border-slate-200 p-6 shadow-sm mb-6">
                <h2 className="font-bold text-slate-800 mb-4 flex items-center gap-2">
                  <AlertCircle className="w-5 h-5 text-amber-500" /> Filler Words Breakdown
                </h2>
                <div className="flex flex-wrap gap-2">
                  {Object.entries(analysis.filler_word_details)
                    .sort(([, a], [, b]) => b - a)
                    .map(([word, count]) => (
                      <span key={word} className="flex items-center gap-1.5 bg-amber-50 border border-amber-200 text-amber-800 px-3 py-1.5 rounded-lg text-sm font-medium">
                        "{word}"
                        <span className="bg-amber-200 text-amber-900 text-xs px-1.5 py-0.5 rounded-md font-bold">{count}×</span>
                      </span>
                    ))}
                </div>
              </div>
            )}

            {/* Repeated Words */}
            {analysis.repeated_words && analysis.repeated_words.length > 0 && (
              <div className="bg-white rounded-2xl border border-slate-200 p-6 shadow-sm mb-6">
                <h2 className="font-bold text-slate-800 mb-4 flex items-center gap-2">
                  <BarChart2 className="w-5 h-5 text-indigo-500" /> Most Repeated Words
                </h2>
                <div className="space-y-2">
                  {analysis.repeated_words.slice(0, 8).map(({ word, count }) => (
                    <div key={word} className="flex items-center gap-3">
                      <span className="w-24 text-sm text-slate-600 font-medium truncate">{word}</span>
                      <div className="flex-1 bg-slate-100 rounded-full h-2 overflow-hidden">
                        <div
                          className="h-full bg-indigo-500 rounded-full"
                          style={{ width: `${Math.min((count / (analysis.repeated_words[0]?.count || 1)) * 100, 100)}%` }}
                        />
                      </div>
                      <span className="text-xs text-slate-500 w-12 text-right">{count}×</span>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Feedback */}
            {analysis.feedback && (
              <div className="bg-white rounded-2xl border border-slate-200 p-6 shadow-sm mb-6">
                <h2 className="font-bold text-slate-800 mb-4 flex items-center gap-2">
                  <MessageSquare className="w-5 h-5 text-indigo-500" /> Personalized Feedback
                </h2>
                <p className="text-slate-700 font-medium mb-4 p-4 bg-indigo-50 rounded-xl border border-indigo-100">
                  {analysis.feedback.overall}
                </p>
                {analysis.feedback.strengths?.length > 0 && (
                  <div className="mb-4">
                    <p className="text-sm font-semibold text-green-700 mb-2">✅ Strengths</p>
                    <ul className="space-y-1">
                      {analysis.feedback.strengths.map((s, i) => (
                        <li key={i} className="text-sm text-slate-600 flex gap-2"><CheckCircle className="w-4 h-4 text-green-500 shrink-0 mt-0.5" />{s}</li>
                      ))}
                    </ul>
                  </div>
                )}
                {analysis.feedback.improvements?.length > 0 && (
                  <div className="mb-4">
                    <p className="text-sm font-semibold text-amber-700 mb-2">⚠️ Areas to Improve</p>
                    <ul className="space-y-1">
                      {analysis.feedback.improvements.map((s, i) => (
                        <li key={i} className="text-sm text-slate-600 flex gap-2"><AlertCircle className="w-4 h-4 text-amber-500 shrink-0 mt-0.5" />{s}</li>
                      ))}
                    </ul>
                  </div>
                )}
                {analysis.feedback.suggestions?.length > 0 && (
                  <div>
                    <p className="text-sm font-semibold text-indigo-700 mb-2">💡 Suggestions</p>
                    <ul className="space-y-1">
                      {analysis.feedback.suggestions.map((s, i) => (
                        <li key={i} className="text-sm text-slate-600 flex gap-2"><span className="text-indigo-400 shrink-0">→</span>{s}</li>
                      ))}
                    </ul>
                  </div>
                )}
                <p className="text-xs text-slate-400 mt-4 italic">{analysis.feedback.disclaimer}</p>
              </div>
            )}

            {/* Transcript */}
            {presentation?.transcript && (
              <div className="bg-white rounded-2xl border border-slate-200 p-6 shadow-sm">
                <h2 className="font-bold text-slate-800 mb-3">Full Transcript</h2>
                <p className="text-slate-600 text-sm leading-relaxed whitespace-pre-wrap">{presentation.transcript}</p>
              </div>
            )}
          </>
        )}
      </main>
    </div>
  );
}
