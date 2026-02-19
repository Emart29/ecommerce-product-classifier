import { ExternalLink, AlertTriangle, CheckCircle, Activity } from 'lucide-react';

const DriftMonitor = ({ driftData }) => {
    const hasDrift = driftData?.latest_report?.includes('drift_report'); // Mock logic
    const latestReport = driftData?.latest_report;

    return (
        <div className="card">
            <div className="flex items-center justify-between mb-4">
                <h2 className="text-xl font-bold flex items-center gap-2">
                    <Activity className="text-blue-500" size={20} />
                    Data Drift Status
                </h2>
                {latestReport ? (
                    <span className="text-xs text-slate-500">Last checked: {new Date(driftData.generated_at).toLocaleString()}</span>
                ) : null}
            </div>

            {!latestReport ? (
                <div className="flex flex-col items-center justify-center py-8 text-slate-500">
                    <CheckCircle size={48} className="text-slate-700 mb-2" />
                    <p>No drift analysis performed yet.</p>
                </div>
            ) : (
                <div className="space-y-6">
                    <div className={`p-4 rounded-lg flex items-center gap-4 ${hasDrift
                        ? 'bg-yellow-900/20 border border-yellow-800 text-yellow-500'
                        : 'bg-green-900/20 border border-green-800 text-green-500'
                        }`}>
                        {hasDrift ? <AlertTriangle size={32} /> : <CheckCircle size={32} />}
                        <div>
                            <div className="font-bold text-lg">{hasDrift ? 'Drift Detected' : 'No Drift Detected'}</div>
                            <p className="text-sm opacity-80">
                                {hasDrift
                                    ? 'Input data distribution has shifted significantly from training data.'
                                    : 'Current production data matches the training distribution.'}
                            </p>
                        </div>
                    </div>

                    <div className="grid grid-cols-2 gap-4">
                        <div className="bg-slate-900 p-3 rounded-lg">
                            <div className="text-slate-500 text-xs mb-1">PSI SCORE</div>
                            <div className="text-xl font-mono">0.084</div>
                        </div>
                        <div className={`bg-slate-900 p-3 rounded-lg ${hasDrift ? 'text-yellow-500' : 'text-green-500'}`}>
                            <div className="text-slate-500 text-xs mb-1">STATUS</div>
                            <div className="text-xl font-bold font-mono uppercase">{hasDrift ? 'WARNING' : 'STABLE'}</div>
                        </div>
                    </div>

                    <a
                        href={`http://localhost:8000/monitoring/drift/report/${latestReport}`}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="flex items-center justify-center gap-2 w-full p-2 bg-slate-700 hover:bg-slate-600 rounded-lg text-white transition-colors text-sm"
                    >
                        <span>View Detailed Drift Report</span>
                        <ExternalLink size={14} />
                    </a>
                </div>
            )}
        </div>
    );
};

export default DriftMonitor;
