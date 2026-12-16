import { useEffect, useState } from 'react'

const API_URL = 'http://127.0.0.1:8000'

function App() {
  // "checking" -> "online" -> or "offline"
  const [status, setStatus] = useState('checking')
  const [database, setDatabase] = useState('')

  // Ask the backend if it is alive when the page first loads.
  useEffect(() => {
    fetch(`${API_URL}/api/health`)
      .then((response) => response.json())
      .then((data) => {
        setStatus('online')
        setDatabase(data.database)
      })
      .catch(() => setStatus('offline'))
  }, [])

  const badge = {
    checking: {
      label: 'Checking backend...',
      style: 'bg-slate-100 text-slate-600',
      dot: 'bg-slate-400',
    },
    online: {
      label: `Backend online · Database ${database}`,
      style: 'bg-emerald-100 text-emerald-700',
      dot: 'bg-emerald-500',
    },
    offline: {
      label: 'Backend offline',
      style: 'bg-red-100 text-red-700',
      dot: 'bg-red-500',
    },
  }[status]

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-white to-teal-50 text-slate-800">
      {/* Top navigation bar */}
      <header className="mx-auto flex max-w-6xl items-center justify-between px-6 py-6">
        <div className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-teal-600 text-white shadow-md">
            <svg
              xmlns="http://www.w3.org/2000/svg"
              viewBox="0 0 24 24"
              fill="currentColor"
              className="h-6 w-6"
            >
              <path d="M10 3h4v7h7v4h-7v7h-4v-7H3v-4h7z" />
            </svg>
          </div>
          <span className="text-xl font-bold tracking-tight">
            MediNexa <span className="text-teal-600">AI</span>
          </span>
        </div>
        <span className="rounded-full bg-teal-100 px-3 py-1 text-xs font-semibold text-teal-700">
          Phase 1 · Foundation
        </span>
      </header>

      {/* Main hero section */}
      <main className="mx-auto max-w-6xl px-6 pb-20 pt-16 text-center">
        <p className="mb-4 text-sm font-semibold uppercase tracking-widest text-teal-600">
          AI-Powered Healthcare Platform
        </p>
        <h1 className="text-5xl font-extrabold tracking-tight sm:text-6xl">
          Smarter Care.
          <span className="block text-teal-600">Seamless Experience.</span>
        </h1>
        <p className="mx-auto mt-6 max-w-2xl text-lg text-slate-600">
          MediNexa AI is a modern healthcare platform designed to make care
          simpler, faster and more connected for patients and doctors alike.
        </p>
        <div className="mt-10 flex flex-wrap justify-center gap-4">
          <button className="rounded-xl bg-teal-600 px-6 py-3 font-semibold text-white shadow-lg transition hover:bg-teal-700">
            Get Started
          </button>
          <button className="rounded-xl border border-slate-300 bg-white px-6 py-3 font-semibold text-slate-700 transition hover:bg-slate-50">
            Learn More
          </button>
        </div>

        {/* Live backend status */}
        <div
          className={`mt-12 inline-flex items-center gap-2 rounded-full px-4 py-2 text-sm font-medium ${badge.style}`}
        >
          <span className={`h-2.5 w-2.5 rounded-full ${badge.dot}`} />
          {badge.label}
        </div>
      </main>

      {/* Footer */}
      <footer className="border-t border-slate-200 py-6 text-center text-sm text-slate-500">
        © 2026 MediNexa AI. All rights reserved.
      </footer>
    </div>
  )
}

export default App