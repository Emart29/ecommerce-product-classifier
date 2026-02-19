import { Link, useLocation } from 'react-router-dom';
import { LayoutDashboard, Send, Activity, BarChart2, Layers } from 'lucide-react';

const Navbar = () => {
    const location = useLocation();

    const navItems = [
        { name: 'Dashboard', path: '/', icon: LayoutDashboard },
        { name: 'Predict', path: '/predict', icon: Send },
        { name: 'Monitoring', path: '/monitoring', icon: Activity },
        { name: 'A/B Test', path: '/ab-test', icon: Layers },
        { name: 'Categories', path: '/categories', icon: BarChart2 },
    ];

    return (
        <nav className="bg-slate-900 border-b border-slate-800 sticky top-0 z-50">
            <div className="container mx-auto px-4">
                <div className="flex items-center justify-between h-16">
                    <div className="flex items-center gap-2">
                        <div className="w-8 h-8 bg-blue-600 rounded-lg flex items-center justify-center">
                            <Activity className="text-white w-5 h-5" />
                        </div>
                        <span className="text-xl font-bold text-white tracking-tight">
                            E-Commerce <span className="text-blue-500">Classifier</span>
                        </span>
                    </div>

                    <div className="flex space-x-4">
                        {navItems.map((item) => {
                            const Icon = item.icon;
                            const isActive = location.pathname === item.path;
                            return (
                                <Link
                                    key={item.path}
                                    to={item.path}
                                    className={`flex items-center gap-2 px-3 py-2 rounded-md font-medium transition-colors ${isActive
                                            ? 'bg-blue-600 text-white'
                                            : 'text-slate-400 hover:text-white hover:bg-slate-800'
                                        }`}
                                >
                                    <Icon size={18} />
                                    <span>{item.name}</span>
                                </Link>
                            );
                        })}
                    </div>
                </div>
            </div>
        </nav>
    );
};

export default Navbar;
