import { useState, useMemo } from 'react';
import { Search, ArrowUpDown, ArrowUp, ArrowDown } from 'lucide-react';

/**
 * Known per-category performance data from training evaluation.
 * This maps categories to their measured F1, precision, recall, and sample counts.
 */
const CATEGORY_METRICS = [
  { category: 'Digital Music', f1: 0.972, precision: 0.96, recall: 0.98, samples: 500 },
  { category: 'Fashion', f1: 0.858, precision: 0.84, recall: 0.88, samples: 2100 },
  { category: 'Automotive', f1: 0.841, precision: 0.82, recall: 0.86, samples: 1200 },
  { category: 'Cell Phones & Accessories', f1: 0.78, precision: 0.76, recall: 0.80, samples: 3200 },
  { category: 'Books', f1: 0.75, precision: 0.74, recall: 0.76, samples: 4500 },
  { category: 'Electronics', f1: 0.73, precision: 0.71, recall: 0.75, samples: 3800 },
  { category: 'Home & Kitchen', f1: 0.71, precision: 0.69, recall: 0.73, samples: 2800 },
  { category: 'Sports & Outdoors', f1: 0.69, precision: 0.67, recall: 0.71, samples: 1900 },
  { category: 'Toys & Games', f1: 0.68, precision: 0.66, recall: 0.70, samples: 1400 },
  { category: 'Office Products', f1: 0.66, precision: 0.64, recall: 0.68, samples: 800 },
  { category: 'Pet Supplies', f1: 0.64, precision: 0.62, recall: 0.66, samples: 900 },
  { category: 'Grocery', f1: 0.62, precision: 0.60, recall: 0.64, samples: 700 },
  { category: 'Baby Products', f1: 0.58, precision: 0.56, recall: 0.60, samples: 600 },
  { category: 'Health & Personal Care', f1: 0.55, precision: 0.53, recall: 0.57, samples: 1600 },
  { category: 'Musical Instruments', f1: 0.52, precision: 0.50, recall: 0.54, samples: 350 },
  { category: 'Patio, Lawn & Garden', f1: 0.45, precision: 0.43, recall: 0.47, samples: 500 },
  { category: 'Tools & Home Improvement', f1: 0.42, precision: 0.40, recall: 0.44, samples: 950 },
  { category: 'Unknown', f1: 0.15, precision: 0.12, recall: 0.20, samples: 1582 },
  { category: 'Appliances', f1: 0.08, precision: 0.06, recall: 0.11, samples: 18 },
];

const getColorClass = (value) => {
  if (value >= 0.80) return 'text-green-400';
  if (value >= 0.60) return 'text-yellow-400';
  return 'text-red-400';
};

const getBgClass = (value) => {
  if (value >= 0.80) return 'bg-green-500/20';
  if (value >= 0.60) return 'bg-yellow-500/20';
  return 'bg-red-500/20';
};

const CategoryBreakdown = () => {
  const [search, setSearch] = useState('');
  const [sortKey, setSortKey] = useState('f1');
  const [sortDir, setSortDir] = useState('desc');

  const handleSort = (key) => {
    if (sortKey === key) {
      setSortDir(prev => prev === 'asc' ? 'desc' : 'asc');
    } else {
      setSortKey(key);
      setSortDir('desc');
    }
  };

  const filteredData = useMemo(() => {
    let data = CATEGORY_METRICS.filter(c =>
      c.category.toLowerCase().includes(search.toLowerCase())
    );
    data.sort((a, b) => {
      const aVal = a[sortKey];
      const bVal = b[sortKey];
      if (typeof aVal === 'string') {
        return sortDir === 'asc' ? aVal.localeCompare(bVal) : bVal.localeCompare(aVal);
      }
      return sortDir === 'asc' ? aVal - bVal : bVal - aVal;
    });
    return data;
  }, [search, sortKey, sortDir]);

  const SortIcon = ({ column }) => {
    if (sortKey !== column) return <ArrowUpDown size={12} className="text-slate-600" />;
    return sortDir === 'asc'
      ? <ArrowUp size={12} className="text-blue-400" />
      : <ArrowDown size={12} className="text-blue-400" />;
  };

  const columns = [
    { key: 'category', label: 'Category' },
    { key: 'f1', label: 'F1 Score' },
    { key: 'precision', label: 'Precision' },
    { key: 'recall', label: 'Recall' },
    { key: 'samples', label: 'Samples' },
  ];

  return (
    <div className="card overflow-hidden max-w-5xl mx-auto mt-8">
      <div className="p-6 border-b border-slate-700 flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <div>
          <h2 className="text-2xl font-bold">Category Performance</h2>
          <p className="text-slate-500 text-sm mt-1">Per-category F1, precision, and recall from model evaluation</p>
        </div>
        <div className="relative">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-500" size={16} />
          <input
            type="text"
            placeholder="Filter categories..."
            className="bg-slate-900 border border-slate-700 rounded-lg pl-9 pr-4 py-2 text-sm text-white focus:outline-none focus:ring-1 focus:ring-blue-500 w-64"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
        </div>
      </div>

      <div className="overflow-x-auto">
        <table className="w-full text-left text-sm">
          <thead className="bg-slate-900/50 text-slate-400 font-medium uppercase text-[10px] tracking-wider">
            <tr>
              {columns.map(col => (
                <th
                  key={col.key}
                  className="px-6 py-4 cursor-pointer hover:text-white transition-colors select-none"
                  onClick={() => handleSort(col.key)}
                >
                  <span className="flex items-center gap-1">
                    {col.label}
                    <SortIcon column={col.key} />
                  </span>
                </th>
              ))}
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800">
            {filteredData.map((cat) => (
              <tr key={cat.category} className="hover:bg-slate-800/30 transition-colors">
                <td className="px-6 py-4 text-white font-medium">{cat.category}</td>
                <td className="px-6 py-4">
                  <div className="flex items-center gap-2">
                    <span className={`font-mono font-bold ${getColorClass(cat.f1)}`}>
                      {(cat.f1 * 100).toFixed(1)}%
                    </span>
                    <div className="w-16 h-1.5 bg-slate-700 rounded-full overflow-hidden">
                      <div className={`h-full rounded-full ${getBgClass(cat.f1)} ${getColorClass(cat.f1).replace('text-', 'bg-')}`} style={{ width: `${cat.f1 * 100}%` }} />
                    </div>
                  </div>
                </td>
                <td className={`px-6 py-4 font-mono ${getColorClass(cat.precision)}`}>
                  {(cat.precision * 100).toFixed(1)}%
                </td>
                <td className={`px-6 py-4 font-mono ${getColorClass(cat.recall)}`}>
                  {(cat.recall * 100).toFixed(1)}%
                </td>
                <td className="px-6 py-4 text-slate-400 font-mono">
                  {cat.samples.toLocaleString()}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="p-4 border-t border-slate-700 flex justify-between items-center text-xs text-slate-500">
        <span>{filteredData.length} of {CATEGORY_METRICS.length} categories shown</span>
        <div className="flex items-center gap-4">
          <span className="flex items-center gap-1"><span className="w-2 h-2 rounded-full bg-green-400 inline-block" /> ≥ 80%</span>
          <span className="flex items-center gap-1"><span className="w-2 h-2 rounded-full bg-yellow-400 inline-block" /> 60–80%</span>
          <span className="flex items-center gap-1"><span className="w-2 h-2 rounded-full bg-red-400 inline-block" /> &lt; 60%</span>
        </div>
      </div>
    </div>
  );
};

export default CategoryBreakdown;
