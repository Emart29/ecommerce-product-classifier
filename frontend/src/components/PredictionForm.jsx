import { useState } from 'react';
import { apiService } from '../services/api';
import { Send, Clock, ShieldCheck, List } from 'lucide-react';

const PredictionForm = () => {
    const [text, setText] = useState('');
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState(null);

    const examples = [
        "Apple iPhone 14 Pro Max 256GB Space Black",
        "Nike Men's Air Max 270 Running Shoe",
        "The Great Gatsby by F. Scott Fitzgerald (Paperback)",
        "Sony WH-1000XM5 Wireless Noise Canceling Headphones",
        "Instant Pot Duo 7-in-1 Electric Pressure Cooker"
    ];

    const handlePredict = async (e) => {
        if (e) e.preventDefault();
        if (!text.trim()) return;

        setLoading(true);
        setError(null);
        try {
            const response = await apiService.predict(text);
            setResult(response.data);
        } catch (err) {
            setError(err.response?.data?.detail || 'Failed to get prediction');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="space-y-6 max-w-4xl mx-auto">
            <div className="card">
                <h2 className="text-xl font-bold mb-4 flex items-center gap-2">
                    <Send className="text-blue-500" size={20} />
                    Test Model Prediction
                </h2>

                <form onSubmit={handlePredict} className="space-y-4">
                    <div>
                        <label className="block text-slate-400 text-sm mb-1">Product Description</label>
                        <textarea
                            className="w-full bg-slate-900 border border-slate-700 rounded-lg p-3 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                            rows="3"
                            placeholder="Enter product title or description..."
                            value={text}
                            onChange={(e) => setText(e.target.value)}
                        />
                    </div>

                    <div className="flex flex-wrap gap-2">
                        {examples.map((ex, i) => (
                            <button
                                key={i}
                                type="button"
                                onClick={() => setText(ex)}
                                className="text-xs px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-300 rounded transition-colors"
                            >
                                Example {i + 1}
                            </button>
                        ))}
                    </div>

                    <button
                        type="submit"
                        disabled={loading || !text.trim()}
                        className="btn-primary w-full disabled:opacity-50 flex items-center justify-center gap-2"
                    >
                        {loading ? 'Processing...' : 'Predict Category'}
                    </button>
                </form>
            </div>

            {error && (
                <div className="bg-red-900/20 border border-red-900/50 text-red-400 p-4 rounded-lg">
                    {error}
                </div>
            )}

            {result && (
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                    <div className="card md:col-span-2">
                        <h3 className="text-slate-400 text-sm mb-2">Prediction Result</h3>
                        <div className="text-3xl font-bold text-white mb-4">{result.category}</div>

                        <div className="space-y-3">
                            <div className="flex justify-between items-center text-sm">
                                <span className="text-slate-400 flex items-center gap-1">
                                    <ShieldCheck size={16} className="text-blue-400" />
                                    Confidence Score
                                </span>
                                <span className="font-mono text-blue-400">{(result.confidence * 100).toFixed(2)}%</span>
                            </div>
                            <div className="w-full bg-slate-700 h-2 rounded-full overflow-hidden">
                                <div
                                    className="bg-blue-500 h-full transition-all duration-1000"
                                    style={{ width: `${result.confidence * 100}%` }}
                                />
                            </div>

                            <div className="flex justify-between items-center text-sm pt-2">
                                <span className="text-slate-400 flex items-center gap-1">
                                    <Clock size={16} className="text-slate-500" />
                                    Processing Time
                                </span>
                                <span className="text-slate-300">{result.processing_time_ms.toFixed(2)} ms</span>
                            </div>
                        </div>
                    </div>

                    <div className="card">
                        <h3 className="text-slate-400 text-sm mb-4 flex items-center gap-1">
                            <List size={16} />
                            Metadata
                        </h3>
                        <div className="space-y-4 text-sm">
                            <div>
                                <div className="text-slate-500 mb-1">Internal Label ID</div>
                                <div className="font-mono bg-slate-900 px-2 py-1 rounded inline-block">#{result.label}</div>
                            </div>
                            <div>
                                <div className="text-slate-500 mb-1">Model Version</div>
                                <div className="text-slate-300">v1 (DistilBERT)</div>
                            </div>
                        </div>
                    </div>
                </div>
            )}
        </div>
    );
};

export default PredictionForm;
