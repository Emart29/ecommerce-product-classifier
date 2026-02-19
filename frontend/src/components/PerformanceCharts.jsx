import { Line, Bar } from 'react-chartjs-2';
import {
    Chart as ChartJS,
    CategoryScale,
    LinearScale,
    PointElement,
    LineElement,
    BarElement,
    Title,
    Tooltip,
    Legend,
    Filler,
} from 'chart.js';

ChartJS.register(
    CategoryScale,
    LinearScale,
    PointElement,
    LineElement,
    BarElement,
    Title,
    Tooltip,
    Legend,
    Filler
);

const PerformanceCharts = ({ dashboardData }) => {
    if (!dashboardData || !dashboardData.time_series) {
        return (
            <div className="card h-64 flex items-center justify-center text-slate-500">
                Loading charts...
            </div>
        );
    }

    const timeSeries = dashboardData.time_series;

    const labels = timeSeries.map(d => d.date);

    const accuracyData = {
        labels,
        datasets: [
            {
                label: 'Daily Avg Confidence',
                data: timeSeries.map(d => d.avg_confidence),
                borderColor: '#3b82f6',
                backgroundColor: 'rgba(59, 130, 246, 0.1)',
                fill: true,
                tension: 0.4,
            }
        ]
    };

    const latencyData = {
        labels,
        datasets: [
            {
                label: 'Avg Latency (ms)',
                data: timeSeries.map(d => d.avg_latency),
                backgroundColor: '#6366f1',
                borderRadius: 4,
            }
        ]
    };

    const chartOptions = {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
            legend: {
                display: false,
            },
            tooltip: {
                backgroundColor: '#1e293b',
                titleColor: '#94a3b8',
                bodyColor: '#f8fafc',
                padding: 12,
                cornerRadius: 8,
            }
        },
        scales: {
            y: {
                grid: { color: 'rgba(51, 65, 85, 0.5)' },
                ticks: { color: '#94a3b8' }
            },
            x: {
                grid: { display: false },
                ticks: { color: '#94a3b8' }
            }
        }
    };

    return (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="card h-80">
                <h3 className="text-slate-400 text-sm font-medium mb-4">Model Confidence Over Time</h3>
                <div className="h-64">
                    <Line data={accuracyData} options={chartOptions} />
                </div>
            </div>

            <div className="card h-80">
                <h3 className="text-slate-400 text-sm font-medium mb-4">Mean Inference Latency (ms)</h3>
                <div className="h-64">
                    <Bar data={latencyData} options={chartOptions} />
                </div>
            </div>
        </div>
    );
};

export default PerformanceCharts;
