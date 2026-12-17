import { useCallback, useEffect, useState } from 'react'
import { Activity, Building2, MapPin, Tags, Database, RefreshCw, Search, AlertCircle } from 'lucide-react'
import ChartCard from './components/ChartCard'
import { getDashboard, getListings } from './services'

function StatCard({ label, value, icon: Icon, accent }) {
  return <div className="stat-card"><div className={`stat-icon ${accent}`}><Icon size={20}/></div>
    <div><p>{label}</p><strong>{Number(value || 0).toLocaleString()}</strong></div></div>
}

export default function App() {
  const [data, setData] = useState(null)
  const [listings, setListings] = useState([])
  const [search, setSearch] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const load = useCallback(async () => {
    setLoading(true); setError('')
    try {
      const [dashboard, rows] = await Promise.all([getDashboard(), getListings({ limit: 8, search: search || undefined })])
      setData(dashboard); setListings(rows)
    } catch (e) {
      setError(e.response?.data?.detail || 'Could not connect to the API. Check that FastAPI and MySQL are running.')
    } finally { setLoading(false) }
  }, [search])

  useEffect(() => { load() }, [load])

  return <main className="app-shell">
    <header className="topbar">
      <div className="brand"><div className="brand-mark"><Building2 size={22}/></div><div><b>ListingIQ</b><small>BUSINESS INTELLIGENCE</small></div></div>
      <div className="top-actions"><span className="live-dot">● API dashboard</span><button className="refresh" onClick={load} disabled={loading}><RefreshCw size={15}/> Refresh</button></div>
    </header>
    <div className="content">
      <section className="welcome"><div><p className="eyebrow">OVERVIEW / BUSINESS DIRECTORY</p><h1>Business Listings Dashboard</h1><p className="subheading">A clear view of your collected business data, all in one place.</p></div>
        <div className="updated"><Activity size={16}/> Live database insights</div></section>
      {error && <div className="error"><AlertCircle size={18}/><span>{error}</span></div>}
      {loading && !data ? <div className="loading">Loading dashboard…</div> : <>
        <section className="stats-grid">
          <StatCard label="Total businesses" value={data?.summary.total_businesses} icon={Building2} accent="purple"/>
          <StatCard label="Cities covered" value={data?.summary.cities} icon={MapPin} accent="teal"/>
          <StatCard label="Categories" value={data?.summary.categories} icon={Tags} accent="amber"/>
          <StatCard label="Data sources" value={data?.summary.sources} icon={Database} accent="pink"/>
        </section>
        <section className="charts-grid">
          <ChartCard title="Businesses by city" data={data?.city || []}/>
          <ChartCard title="Businesses by category" data={data?.category || []} type="pie"/>
          <ChartCard title="Businesses by source" data={data?.source || []} type="bar"/>
        </section>
        <section className="panel table-panel">
          <div className="panel-heading table-heading"><div><h2>Recent business listings</h2><p className="muted">A sample of records stored in MySQL</p></div>
            <label className="search"><Search size={16}/><input value={search} onChange={e => setSearch(e.target.value)} placeholder="Search businesses…"/></label>
          </div>
          <div className="table-scroll"><table><thead><tr><th>BUSINESS NAME</th><th>CATEGORY</th><th>CITY</th><th>SOURCE</th></tr></thead>
            <tbody>{listings.map(row => <tr key={row.id}><td className="business-name">{row.business_name}</td><td><span className="category-pill">{row.category}</span></td><td>{row.city}</td><td>{row.source}</td></tr>)}
              {listings.length === 0 && <tr><td colSpan="4" className="empty">No matching records found.</td></tr>}</tbody></table></div>
        </section>
      </>}
      <footer>ListingIQ <span>•</span> Built with React, FastAPI & MySQL</footer>
    </div>
  </main>
}
