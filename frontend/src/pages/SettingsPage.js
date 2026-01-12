import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { useAuth } from '../contexts/AuthContext';
import { DashboardLayout } from '../components/DashboardLayout';
import { Button } from '../components/ui/button';
import { Input } from '../components/ui/input';
import { Label } from '../components/ui/label';
import { toast } from 'sonner';
import { Save } from 'lucide-react';

export const SettingsPage = () => {
  const { getAuthHeaders } = useAuth();
  const [settings, setSettings] = useState({
    bot_token: '',
    admin_telegram_id: '',
    payment_card: '',
    resume_price: 15000,
    api_key: ''
  });
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchSettings();
  }, []);

  const fetchSettings = async () => {
    try {
      const API_URL = process.env.REACT_APP_BACKEND_URL;
      const response = await axios.get(`${API_URL}/api/settings`, getAuthHeaders());
      setSettings(response.data);
    } catch (error) {
      console.error('Error fetching settings:', error);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      const API_URL = process.env.REACT_APP_BACKEND_URL;
      await axios.put(`${API_URL}/api/settings`, settings, getAuthHeaders());
      toast.success('Sozlamalar saqlandi!');
    } catch (error) {
      console.error('Error saving settings:', error);
      toast.error('Xatolik yuz berdi');
    } finally {
      setLoading(false);
    }
  };

  return (
    <DashboardLayout>
      <div className="p-6 md:p-8 lg:p-10" data-testid="settings-page">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-slate-900 tracking-tight" style={{ fontFamily: 'Manrope, sans-serif' }}>
            Sozlamalar
          </h1>
          <p className="text-slate-600 mt-2">Telegram bot va to'lov sozlamalari</p>
        </div>

        <div className="max-w-3xl">
          <form onSubmit={handleSubmit} className="bg-white rounded-xl p-6 border border-slate-200 shadow-sm space-y-6" data-testid="settings-form">
            <div className="space-y-2">
              <Label htmlFor="bot_token">Telegram Bot Token</Label>
              <Input
                id="bot_token"
                data-testid="bot-token-input"
                value={settings.bot_token}
                onChange={(e) => setSettings({ ...settings, bot_token: e.target.value })}
                placeholder="123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11"
              />
              <p className="text-sm text-slate-500">@BotFather dan olingan bot token</p>
            </div>

            <div className="space-y-2">
              <Label htmlFor="admin_telegram_id">Admin Telegram ID</Label>
              <Input
                id="admin_telegram_id"
                data-testid="admin-telegram-id-input"
                value={settings.admin_telegram_id}
                onChange={(e) => setSettings({ ...settings, admin_telegram_id: e.target.value })}
                placeholder="123456789"
              />
              <p className="text-sm text-slate-500">To'lov xabarlari keladigan Telegram ID</p>
            </div>

            <div className="space-y-2">
              <Label htmlFor="payment_card">To'lov karta raqami</Label>
              <Input
                id="payment_card"
                data-testid="payment-card-input"
                value={settings.payment_card}
                onChange={(e) => setSettings({ ...settings, payment_card: e.target.value })}
                placeholder="8600 1234 5678 9012"
              />
              <p className="text-sm text-slate-500">Foydalanuvchilarga ko'rsatiladigan karta raqami</p>
            </div>

            <div className="space-y-2">
              <Label htmlFor="resume_price">Resume narxi (so'm)</Label>
              <Input
                id="resume_price"
                type="number"
                data-testid="resume-price-input"
                value={settings.resume_price}
                onChange={(e) => setSettings({ ...settings, resume_price: parseFloat(e.target.value) })}
                placeholder="15000"
              />
              <p className="text-sm text-slate-500">Watermark olib tashlash narxi</p>
            </div>

            <div className="space-y-2">
              <Label htmlFor="api_key">AI API Key (ixtiyoriy)</Label>
              <Input
                id="api_key"
                data-testid="api-key-input"
                value={settings.api_key}
                onChange={(e) => setSettings({ ...settings, api_key: e.target.value })}
                placeholder="sk-..."
                type="password"
              />
              <p className="text-sm text-slate-500">O'z API kalitingizdan foydalanish uchun</p>
            </div>

            <Button type="submit" disabled={loading} data-testid="save-settings-button" className="flex items-center gap-2">
              <Save className="w-4 h-4" />
              {loading ? 'Saqlanmoqda...' : 'Saqlash'}
            </Button>
          </form>
        </div>
      </div>
    </DashboardLayout>
  );
};