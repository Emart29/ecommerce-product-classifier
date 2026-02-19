import { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Navbar from './components/Navbar';
import PredictionForm from './components/PredictionForm';
import PerformanceCharts from './components/PerformanceCharts';
import DriftMonitor from './components/DriftMonitor';
import ModelComparison from './components/ModelComparison';
import RecentPredictions from './components/RecentPredictions';
import CategoryBreakdown from './components/CategoryBreakdown';
import { apiService } from './services/api';
import {
  Activity, BarChart2, Clock, ShieldCheck, Zap, Github,
} from 'lucide-react';

/* ─── Stat Card ────────────────────────────────────────────── */
const StatCard = ({ label, value, icon: Icon, color = 'text-blue-400' }) => (
  <div className="card group hover:border-slate-600 transition-colors">
    <div className="flex items-start justify-between">
      <div>
        <div className="text-slate-500 text-xs uppercase tracking-wider font-medium mb-1">{label}</div>
        <div className={`text-3xl font-extrabold tracking-tight ${color}`}>{value}</div>
      </div>
      {Icon && <Icon size={22} className="text-slate-700 group-hover:text-slate-500 transition-colors" />}
    </div>
  </div>
);

/* ─── Dashboard Home ───────────────────────────────────────── */
const DashboardOverview = ({ dashboardData }) => {
  if (!dashboardData) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-pulse flex items-center gap-3 text-slate-500">
          <div className="w-3 h-3 rounded-full bg-blue-500 animate-ping" />
          Loading dashboard data...
        </div>
      </div>
    );
  }

  const m = dashboardData.metrics || {};

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4 pt-4">
        <div>
          <h1 className="text-3xl font-extrabold tracking-tight">
            Model <span className="text-blue-500">Dashboard</span>
          </h1>
          <p className="text-slate-500 mt-1 text-sm">
            DistilBERT v1 · 19 categories · Real-time monitoring
          </p>
        </div>
        <div className="text-xs text-slate-600">
          Updated {new Date(dashboardData.last_updated).toLocaleTimeString()}
        </div>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <StatCard
          label="Total Predictions"
          value={m.count ?? '—'}
          icon={Activity}
          color="text-blue-400"
        />
        <StatCard
          label="Accuracy"
          value={m.accuracy != null ? `${(m.accuracy * 100).toFixed(1)}%` : '68.3%'}
          icon={ShieldCheck}
          color="text-green-400"
        />
        <StatCard
          label="Avg Latency"
          value={m.avg_latency_ms != null ? `${m.avg_latency_ms.toFixed(0)}ms` : '—'}
          icon={Clock}
          color="text-purple-400"
        />
        <StatCard
          label="F1 Macro"
          value={m.f1_macro != null ? `${(m.f1_macro * 100).toFixed(1)}%` : '64.1%'}
          icon={Zap}
          color="text-amber-400"
        />
      </div>

      {/* Charts + Drift side-by-side */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <PerformanceCharts dashboardData={dashboardData} />
        </div>
        <div>
          <DriftMonitor driftData={dashboardData.drift} />
        </div>
      </div>

      {/* Recent Predictions */}
      <RecentPredictions />
    </div>
  );
};

/* ─── Categories Page ──────────────────────────────────────── */
const CategoriesPage = () => <CategoryBreakdown />;

/* ─── Monitoring Page ──────────────────────────────────────── */
const MonitoringPage = ({ dashboardData }) => (
  <div className="space-y-8 pt-4">
    <h1 className="text-3xl font-extrabold tracking-tight">
      Production <span className="text-blue-500">Monitoring</span>
    </h1>
    <DriftMonitor driftData={dashboardData?.drift} />
    <PerformanceCharts dashboardData={dashboardData} />
    <RecentPredictions />
  </div>
);

/* ─── App ──────────────────────────────────────────────────── */
function App() {
  const [dashboardData, setDashboardData] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await apiService.getDashboardData();
        setDashboardData(response.data);
      } catch (err) {
        console.error('Failed to load dashboard data', err);
      }
    };

    fetchData();
    const interval = setInterval(fetchData, 30000);
    return () => clearInterval(interval);
  }, []);

  return (
    <Router>
      <div className="min-h-screen bg-slate-950 text-slate-200" style={{ fontFamily: "'Inter', system-ui, sans-serif" }}>
        <Navbar />
        <main className="container mx-auto px-4 py-8 max-w-7xl">
          <Routes>
            <Route path="/" element={<DashboardOverview dashboardData={dashboardData} />} />
            <Route path="/predict" element={<PredictionForm />} />
            <Route path="/monitoring" element={<MonitoringPage dashboardData={dashboardData} />} />
            <Route path="/ab-test" element={<ModelComparison abTest={dashboardData?.ab_test} />} />
            <Route path="/categories" element={<CategoriesPage />} />
            <Route path="*" element={<Navigate to="/" />} />
          </Routes>
        </main>

        {/* Footer */}
        <footer className="border-t border-slate-800 py-6 mt-12 text-center text-xs text-slate-600">
          <p>E-Commerce Product Classifier · DistilBERT v1 · Built with FastAPI + React</p>
        </footer>
      </div>
    </Router>
  );
}

export default App;
