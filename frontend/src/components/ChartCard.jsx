import { ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid, PieChart, Pie, Cell, Legend } from 'recharts'

const COLORS = ['#5b6cf9', '#19a7a1', '#f59e0b', '#e879a6', '#8b5cf6', '#64748b', '#10b981', '#f97316']
export default function ChartCard({ title, data, type = 'bar' }) {
  return <section className="panel chart-panel">
    <div className="panel-heading"><h2>{title}</h2><span className="muted">{data.length} groups</span></div>
    {data.length === 0 ? <div className="empty">No data available yet.</div> :
      <div className="chart-wrap">
        <ResponsiveContainer width="100%" height="100%">
          {type === 'pie' ?
            <PieChart><Pie data={data} dataKey="count" nameKey="name" cx="50%" cy="45%" outerRadius={105} innerRadius={55} paddingAngle={2}>
              {data.map((entry, i) => <Cell key={entry.name} fill={COLORS[i % COLORS.length]} />)}
            </Pie><Tooltip /><Legend verticalAlign="bottom" height={36} /></PieChart> :
            <BarChart data={data} margin={{ top: 12, right: 10, left: -16, bottom: 48 }}>
              <CartesianGrid strokeDasharray="3 3" vertical={false} />
              <XAxis dataKey="name" angle={-28} textAnchor="end" interval={0} height={65} tick={{ fontSize: 11 }} />
              <YAxis allowDecimals={false} tick={{ fontSize: 11 }} />
              <Tooltip /><Bar dataKey="count" fill="#5b6cf9" radius={[6, 6, 0, 0]} maxBarSize={42} />
            </BarChart>}
        </ResponsiveContainer>
      </div>}
  </section>
}
