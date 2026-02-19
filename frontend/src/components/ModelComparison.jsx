import { Trophy, TrendingUp, HelpCircle } from 'lucide-react';

const ModelComparison = ({ abTest }) => {
    if (!abTest || !abTest.model_a) {
        return (
            <div className="card h-64 flex flex-col items-center justify-center text-slate-500">
                <HelpCircle size={48} className="mb-2 opacity-20" />
                <p>No active A/B tests found.</p>
            </div>
        );
    }

    const { model_a, model_b, statistical_significance, winner } = abTest;

    return (
        <div className="card">
            <h2 className="text-xl font-bold mb-6 flex items-center gap-2">
                <Trophy className="text-yellow-500" size={20} />
                Model Performance Comparison (A/B Test)
            </h2>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mb-8">
                {/* Model A */}
                <div className={`p-4 rounded-xl border-2 ${winner === 'model_a' ? 'border-blue-500 bg-blue-900/10' : 'border-slate-800 bg-slate-900/50'}`}>
                    <div className="flex justify-between items-start mb-4">
                        <div>
                            <span className="text-xs text-slate-500 uppercase font-bold tracking-wider">Baseline</span>
                            <h3 className="text-xl font-bold text-white">Model v1</h3>
                        </div>
                        {winner === 'model_a' && <span className="badge-success">WINNER</span>}
                    </div>
                    <div className="space-y-4">
                        <div>
                            <div className="text-slate-500 text-sm">Accuracy</div>
                            <div className="text-2xl font-bold">{(model_a.accuracy * 100).toFixed(1)}%</div>
                        </div>
                        <div className="h-1 bg-slate-700 rounded-full overflow-hidden">
                            <div className="bg-slate-400 h-full" style={{ width: `${model_a.accuracy * 100}%` }} />
                        </div>
                        <div className="text-xs text-slate-500">Samples: {model_a.samples}</div>
                    </div>
                </div>

                {/* Model B */}
                <div className={`p-4 rounded-xl border-2 ${winner === 'model_b' ? 'border-blue-500 bg-blue-900/10' : 'border-slate-800 bg-slate-900/50'}`}>
                    <div className="flex justify-between items-start mb-4">
                        <div>
                            <span className="text-xs text-blue-500 uppercase font-bold tracking-wider">Challenger</span>
                            <h3 className="text-xl font-bold text-white">Model v1.1 (Experimental)</h3>
                        </div>
                        {winner === 'model_b' && <span className="bg-blue-500 text-white text-[10px] px-2 py-0.5 rounded font-bold">WINNER</span>}
                    </div>
                    <div className="space-y-4">
                        <div>
                            <div className="text-slate-500 text-sm">Accuracy</div>
                            <div className="text-2xl font-bold text-blue-400">{(model_b.accuracy * 100).toFixed(1)}%</div>
                        </div>
                        <div className="h-1 bg-slate-700 rounded-full overflow-hidden">
                            <div className="bg-blue-500 h-full" style={{ width: `${model_b.accuracy * 100}%` }} />
                        </div>
                        <div className="text-xs text-slate-500">Samples: {model_b.samples}</div>
                    </div>
                </div>
            </div>

            <div className="bg-slate-900/80 p-6 rounded-xl border border-slate-700">
                <h4 className="font-bold mb-4 flex items-center gap-2">
                    <TrendingUp size={18} className="text-blue-500" />
                    Statistical Analysis
                </h4>
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-6">
                    <div>
                        <div className="text-slate-500 text-xs mb-1">P-VALUE</div>
                        <div className="font-mono text-lg">{statistical_significance.p_value.toFixed(4)}</div>
                    </div>
                    <div>
                        <div className="text-slate-500 text-xs mb-1">IMPROVEMENT</div>
                        <div className={`text-lg font-bold ${statistical_significance.improvement >= 0 ? 'text-green-500' : 'text-red-500'}`}>
                            {statistical_significance.improvement >= 0 ? '+' : ''}{(statistical_significance.improvement * 100).toFixed(2)}%
                        </div>
                    </div>
                    <div>
                        <div className="text-slate-500 text-xs mb-1">SIGNIFICANCE</div>
                        <div className="text-lg">
                            {statistical_significance.is_significant ? (
                                <span className="text-green-500 font-bold">YES (α=0.05)</span>
                            ) : (
                                <span className="text-slate-500">Not Significant</span>
                            )}
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default ModelComparison;
