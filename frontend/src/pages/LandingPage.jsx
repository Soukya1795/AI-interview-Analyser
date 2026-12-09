import { Link } from 'react-router-dom';
import { Mic, BarChart2, MessageSquare, Shield, ChevronRight, Star } from 'lucide-react';

const features = [
  { icon: Mic, title: 'Speech-to-Text', desc: 'Powered by OpenAI Whisper — accurate transcription of your presentations.' },
  { icon: BarChart2, title: 'Deep Analysis', desc: 'Speaking speed, filler words, repeated words, and pause detection.' },
  { icon: MessageSquare, title: 'AI Feedback', desc: 'Personalized, actionable suggestions to improve your communication.' },
  { icon: Shield, title: 'Secure & Private', desc: 'Your recordings are stored securely and only accessible to you.' },
];

export default function LandingPage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-950 via-indigo-900 to-purple-900">
      {/* Header */}
      <header className="max-w-7xl mx-auto px-6 py-6 flex justify-between items-center">
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 bg-indigo-400 rounded-lg flex items-center justify-center">
            <Mic className="w-5 h-5 text-white" />
          </div>
          <span className="text-white font-bold text-xl">PresentAI</span>
        </div>
        <div className="flex items-center gap-3">
          <Link to="/login" className="text-indigo-200 hover:text-white text-sm font-medium transition-colors">
            Sign In
          </Link>
          <Link to="/register" className="bg-indigo-500 hover:bg-indigo-400 text-white px-4 py-2 rounded-lg text-sm font-medium transition-colors">
            Get Started Free
          </Link>
        </div>
      </header>

      {/* Hero */}
      <section className="max-w-5xl mx-auto px-6 py-20 text-center">
        <div className="inline-flex items-center gap-2 bg-indigo-800/50 border border-indigo-600/50 text-indigo-300 text-sm px-4 py-2 rounded-full mb-6">
          <Star className="w-4 h-4" />
          AI-Powered Presentation Coaching
        </div>
        <h1 className="text-5xl md:text-6xl font-bold text-white leading-tight mb-6">
          Practice Smarter,<br />
          <span className="text-transparent bg-clip-text bg-gradient-to-r from-indigo-400 to-purple-400">
            Present Better
          </span>
        </h1>
        <p className="text-xl text-indigo-200 max-w-2xl mx-auto mb-10 leading-relaxed">
          Upload your presentation recording and get instant AI feedback on your speaking speed,
          filler words, pauses, and a personalized performance score.
        </p>
        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <Link
            to="/register"
            className="inline-flex items-center justify-center gap-2 bg-indigo-500 hover:bg-indigo-400 text-white px-8 py-4 rounded-xl font-semibold text-lg transition-all hover:scale-105 shadow-lg shadow-indigo-900/50"
          >
            Start Analyzing Free
            <ChevronRight className="w-5 h-5" />
          </Link>
          <Link
            to="/login"
            className="inline-flex items-center justify-center gap-2 border border-indigo-500/50 text-indigo-200 hover:bg-indigo-800/50 px-8 py-4 rounded-xl font-semibold text-lg transition-all"
          >
            Sign In
          </Link>
        </div>
      </section>

      {/* Features */}
      <section className="max-w-6xl mx-auto px-6 py-16">
        <h2 className="text-3xl font-bold text-white text-center mb-12">
          Everything you need to improve
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {features.map(({ icon: Icon, title, desc }) => (
            <div key={title} className="bg-white/5 border border-white/10 rounded-2xl p-6 hover:bg-white/10 transition-colors">
              <div className="w-10 h-10 bg-indigo-500/20 rounded-lg flex items-center justify-center mb-4">
                <Icon className="w-5 h-5 text-indigo-400" />
              </div>
              <h3 className="text-white font-semibold mb-2">{title}</h3>
              <p className="text-indigo-300 text-sm leading-relaxed">{desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* CTA */}
      <section className="max-w-3xl mx-auto px-6 py-16 text-center">
        <div className="bg-white/5 border border-white/10 rounded-3xl p-10">
          <h2 className="text-3xl font-bold text-white mb-4">Ready to become a better speaker?</h2>
          <p className="text-indigo-300 mb-8">Join students and professionals improving their presentations every day.</p>
          <Link
            to="/register"
            className="inline-flex items-center gap-2 bg-indigo-500 hover:bg-indigo-400 text-white px-8 py-4 rounded-xl font-semibold text-lg transition-all hover:scale-105"
          >
            Create Free Account
            <ChevronRight className="w-5 h-5" />
          </Link>
        </div>
      </section>

      {/* Footer */}
      <footer className="text-center py-8 text-indigo-400 text-sm border-t border-white/10">
        <p>© 2024 PresentAI · Built with FastAPI + React · AI powered by OpenAI Whisper</p>
      </footer>
    </div>
  );
}
