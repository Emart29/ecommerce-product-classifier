import { useState, useEffect } from 'react';
import { apiService } from '../services/api';
import { Check, X, ChevronLeft, ChevronRight, Search, Download } from 'lucide-react';

const RecentPredictions = () => {
    const [predictions, setPredictions] = useState([]);
    const [loading, setLoading] = useState(true);
    const [page, setPage] = useState(0);
    const [search, setSearch] = useState('');
    const limit = 10;

    useEffect(() => {
        fetchPredictions();
    }, [page]);

    const fetchPredictions = async () => {
        setLoading(true);
        try {
            const response = await apiService.getRecentPredictions(limit, page * limit);
            setPredictions(response.data);
        } catch (err) {
            console.error('Failed to fetch predictions', err);
        } finally {
            setLoading(false);
        }
    };

    const handleDownload = () => {
        const csvContent = "data:text/csv;charset=utf-8,"
            + ["Timestamp,Text,Predicted,True,Confidence"].join(",") + "\n"
            + predictions.map(p => `${p.timestamp},"${p.text}",${p.predicted_label},${p.true_label || ''},${p.confidence}`).join("\n");

        const encodedUri = encodeURI(csvContent);
        const link = document.createElement("a");
        link.setAttribute("href", encodedUri);
        link.setAttribute("download", "predictions.csv");
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
    };

    const filteredPredictions = predictions.filter(p =>
        p.text.toLowerCase().includes(search.toLowerCase()) ||
        p.predicted_label.toLowerCase().includes(search.toLowerCase())
    );

    return (
        <div className="card overflow-hidden">
            <div className="p-6 border-b border-slate-700 flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
                <h2 className="text-xl font-bold">Recent Predictions</h2>

                <div className="flex items-center gap-2 w-full sm:w-auto">
                    <div className="relative flex-grow sm:flex-grow-0">
                        <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-500" size={16} />
                        <input
                            type="text"
                            placeholder="Search predictions..."
                            className="bg-slate-900 border border-slate-700 rounded-lg pl-9 pr-4 py-2 text-sm text-white focus:outline-none focus:ring-1 focus:ring-blue-500 w-full"
                            value={search}
                            onChange={(e) => setSearch(e.target.value)}
                        />
                    </div>
                    <button
                        onClick={handleDownload}
                        className="p-2 bg-slate-800 hover:bg-slate-700 rounded-lg text-slate-300 transition-colors"
                        title="Download CSV"
                    >
                        <Download size={20} />
                    </button>
                </div>
            </div>

            <div className="overflow-x-auto">
                <table className="w-full text-left text-sm">
                    <thead className="bg-slate-900/50 text-slate-400 font-medium uppercase text-[10px] tracking-wider">
                        <tr>
                            <th className="px-6 py-4">Timestamp</th>
                            <th className="px-6 py-4">Product Text</th>
                            <th className="px-6 py-4">Predicted Category</th>
                            <th className="px-6 py-4">Confidence</th>
                            <th className="px-6 py-4">Status</th>
                        </tr>
                    </thead>
                    <tbody className="divide-y divide-slate-800">
                        {loading ? (
                            [...Array(5)].map((_, i) => (
                                <tr key={i} className="animate-pulse">
                                    <td colSpan="5" className="px-6 py-4 h-12 bg-slate-800/20"></td>
                                </tr>
                            ))
                        ) : filteredPredictions.length === 0 ? (
                            <tr>
                                <td colSpan="5" className="px-6 py-12 text-center text-slate-500">
                                    No predictions found.
                                </td>
                            </tr>
                        ) : (
                            filteredPredictions.map((p) => {
                                const isCorrect = p.true_label && p.true_label === p.predicted_label;
                                return (
                                    <tr key={p.id} className="hover:bg-slate-800/30 transition-colors">
                                        <td className="px-6 py-4 text-slate-400 whitespace-nowrap">
                                            {new Date(p.timestamp).toLocaleTimeString()}
                                        </td>
                                        <td className="px-6 py-4 text-white max-w-xs truncate" title={p.text}>
                                            {p.text}
                                        </td>
                                        <td className="px-6 py-4 text-slate-300">
                                            {p.predicted_label}
                                        </td>
                                        <td className="px-6 py-4 font-mono">
                                            {(p.confidence * 100).toFixed(1)}%
                                        </td>
                                        <td className="px-6 py-4">
                                            {p.true_label ? (
                                                isCorrect ? (
                                                    <span className="flex items-center gap-1 text-green-500 font-medium">
                                                        <Check size={14} /> Correct
                                                    </span>
                                                ) : (
                                                    <span className="flex items-center gap-1 text-red-500 font-medium">
                                                        <X size={14} /> Wrong
                                                    </span>
                                                )
                                            ) : (
                                                <span className="text-slate-500 italic">Unlabeled</span>
                                            )}
                                        </td>
                                    </tr>
                                );
                            })
                        )}
                    </tbody>
                </table>
            </div>

            <div className="p-4 border-t border-slate-700 flex justify-between items-center text-sm text-slate-400">
                <div>Showing Page {page + 1}</div>
                <div className="flex gap-2">
                    <button
                        disabled={page === 0}
                        onClick={() => setPage(p => p - 1)}
                        className="p-1 hover:bg-slate-800 rounded disabled:opacity-30"
                    >
                        <ChevronLeft size={20} />
                    </button>
                    <button
                        onClick={() => setPage(p => p + 1)}
                        className="p-1 hover:bg-slate-800 rounded disabled:opacity-30"
                    >
                        <ChevronRight size={20} />
                    </button>
                </div>
            </div>
        </div>
    );
};

export default RecentPredictions;
