import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { useAuth } from '../contexts/AuthContext';
import { DashboardLayout } from '../components/DashboardLayout';
import { Users, FileText, CreditCard, DollarSign } from 'lucide-react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

const StatCard = ({ title, value, icon: Icon, color }) => (
  <div className="bg-white rounded-xl p-6 border border-slate-200 shadow-sm hover:shadow-md transition-shadow" data-testid={`stat-card-${title.toLowerCase().replace(/\s+/g, '-')}`}>
    <div className="flex items-center justify-between">
      <div>
        <p className="text-sm text-slate-600 mb-1">{title}</p>
        <p className="text-3xl font-bold text-slate-900" style={{ fontFamily: 'Manrope, sans-serif' }}>{value}</p>
      </div>
      <div className={`w-12 h-12 rounded-lg flex items-center justify-center ${color}`}>
        <Icon className="w-6 h-6 text-white" />
      </div>
    </div>
  </div>
);

export const DashboardPage = () => {
  const { getAuthHeaders } = useAuth();
  const [stats, setStats] = useState({
    total_users: 0,
    total_resumes: 0,
    approved_payments: 0,
    total_revenue: 0
  });
  const [dailyStats, setDailyStats] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchStats();
    fetchDailyStats();
  }, []);

  const fetchStats = async () => {
    try {
      const API_URL = process.env.REACT_APP_BACKEND_URL;
      const response = await axios.get(`${API_URL}/api/analytics/stats`, getAuthHeaders());
      setStats(response.data);
    } catch (error) {
      console.error('Error fetching stats:', error);
    }
  };

  const fetchDailyStats = async () => {
    try {
      const API_URL = process.env.REACT_APP_BACKEND_URL;
      const response = await axios.get(`${API_URL}/api/analytics/daily`, getAuthHeaders());
      setDailyStats(response.data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching daily stats:', error);
      setLoading(false);
    }
  };

  return (
    <DashboardLayout>
      <div className="p-6 md:p-8 lg:p-10" data-testid="dashboard-page">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-slate-900 tracking-tight" style={{ fontFamily: 'Manrope, sans-serif' }}>
            Boshqaruv paneli
          </h1>
          <p className="text-slate-600 mt-2">Resume Builder statistikasi</p>
        </div>

        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <StatCard 
            title="Jami foydalanuvchilar" 
            value={stats.total_users} 
            icon={Users} 
            color="bg-blue-500"
          />
          <StatCard 
            title="Jami rezyumelar" 
            value={stats.total_resumes} 
            icon={FileText} 
            color="bg-green-500"
          />
          <StatCard 
            title="Tasdiqlangan to'lovlar" 
            value={stats.approved_payments} 
            icon={CreditCard} 
            color="bg-purple-500"
          />
          <StatCard 
            title="Jami tushum" 
            value={`${(stats.total_revenue / 1000).toFixed(0)}k so'm`} 
            icon={DollarSign} 
            color="bg-orange-500"
          />
        </div>

        {/* Chart */}
        <div className="bg-white rounded-xl p-6 border border-slate-200 shadow-sm" data-testid="revenue-chart">
          <h2 className="text-xl font-bold text-slate-900 mb-6" style={{ fontFamily: 'Manrope, sans-serif' }}>
            So'nggi 7 kunlik statistika
          </h2>
          {loading ? (
            <div className="h-80 flex items-center justify-center">
              <p className="text-slate-500">Yuklanmoqda...</p>
            </div>
          ) : (
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={dailyStats}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="date" stroke="#64748b" />
                <YAxis stroke="#64748b" />
                <Tooltip />
                <Line type="monotone" dataKey="users" stroke="#3b82f6" strokeWidth={2} name="Foydalanuvchilar" />
                <Line type="monotone" dataKey="resumes" stroke="#10b981" strokeWidth={2} name="Rezyumelar" />
              </LineChart>
            </ResponsiveContainer>
          )}
        </div>
      </div>
    </DashboardLayout>
  );
};