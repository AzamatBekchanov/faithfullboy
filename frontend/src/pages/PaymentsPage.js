import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { useAuth } from '../contexts/AuthContext';
import { DashboardLayout } from '../components/DashboardLayout';
import { Button } from '../components/ui/button';
import { Dialog, DialogContent, DialogHeader, DialogTitle } from '../components/ui/dialog';
import { toast } from 'sonner';
import { Check, X, Eye } from 'lucide-react';

export const PaymentsPage = () => {
  const { getAuthHeaders } = useAuth();
  const [payments, setPayments] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedImage, setSelectedImage] = useState(null);
  const [showImageModal, setShowImageModal] = useState(false);

  useEffect(() => {
    fetchPayments();
  }, []);

  const fetchPayments = async () => {
    try {
      const API_URL = process.env.REACT_APP_BACKEND_URL;
      const response = await axios.get(`${API_URL}/api/payments`, getAuthHeaders());
      setPayments(response.data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching payments:', error);
      setLoading(false);
    }
  };

  const handleApprove = async (paymentId) => {
    try {
      const API_URL = process.env.REACT_APP_BACKEND_URL;
      await axios.put(`${API_URL}/api/payments/${paymentId}/approve`, {}, getAuthHeaders());
      toast.success("To'lov tasdiqlandi!");
      fetchPayments();
    } catch (error) {
      console.error('Error approving payment:', error);
      toast.error('Xatolik yuz berdi');
    }
  };

  const handleReject = async (paymentId) => {
    try {
      const API_URL = process.env.REACT_APP_BACKEND_URL;
      await axios.put(`${API_URL}/api/payments/${paymentId}/reject`, {}, getAuthHeaders());
      toast.success("To'lov rad etildi");
      fetchPayments();
    } catch (error) {
      console.error('Error rejecting payment:', error);
      toast.error('Xatolik yuz berdi');
    }
  };

  const viewImage = (imageUrl) => {
    setSelectedImage(imageUrl);
    setShowImageModal(true);
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('uz-UZ', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const getStatusBadge = (status) => {
    const badges = {
      pending: 'bg-yellow-100 text-yellow-700',
      approved: 'bg-green-100 text-green-700',
      rejected: 'bg-red-100 text-red-700'
    };

    const labels = {
      pending: 'Kutilmoqda',
      approved: 'Tasdiqlangan',
      rejected: 'Rad etilgan'
    };

    return (
      <span className={`px-3 py-1 rounded-full text-xs font-medium ${badges[status]}`}>
        {labels[status]}
      </span>
    );
  };

  return (
    <DashboardLayout>
      <div className="p-6 md:p-8 lg:p-10" data-testid="payments-page">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-slate-900 tracking-tight" style={{ fontFamily: 'Manrope, sans-serif' }}>
            To'lovlar
          </h1>
          <p className="text-slate-600 mt-2">To'lov so'rovlarini boshqarish</p>
        </div>

        {/* Payments Table */}
        <div className="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden" data-testid="payments-table">
          {loading ? (
            <div className="p-12 text-center">
              <p className="text-slate-500">Yuklanmoqda...</p>
            </div>
          ) : payments.length === 0 ? (
            <div className="p-12 text-center">
              <p className="text-slate-500">To'lovlar topilmadi</p>
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="bg-slate-50 border-b border-slate-200">
                  <tr>
                    <th className="px-6 py-3 text-left text-xs font-medium text-slate-500 uppercase tracking-wider">
                      Foydalanuvchi ID
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-slate-500 uppercase tracking-wider">
                      Summa
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-slate-500 uppercase tracking-wider">
                      Sana
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-slate-500 uppercase tracking-wider">
                      Chek
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-slate-500 uppercase tracking-wider">
                      Status
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-slate-500 uppercase tracking-wider">
                      Amallar
                    </th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-200">
                  {payments.map((payment) => (
                    <tr key={payment.id} className="hover:bg-slate-50 transition-colors" data-testid={`payment-row-${payment.id}`}>
                      <td className="px-6 py-4 whitespace-nowrap">
                        <div className="text-sm text-slate-900">{payment.user_id}</div>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        <div className="text-sm font-medium text-slate-900">{payment.amount.toLocaleString()} so'm</div>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        <div className="text-sm text-slate-600">{formatDate(payment.created_at)}</div>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        {payment.receipt_image ? (
                          <Button 
                            variant="ghost" 
                            size="sm" 
                            onClick={() => viewImage(payment.receipt_image)}
                            data-testid={`view-receipt-${payment.id}`}
                            className="flex items-center gap-2"
                          >
                            <Eye className="w-4 h-4" />
                            Ko'rish
                          </Button>
                        ) : (
                          <span className="text-sm text-slate-400">-</span>
                        )}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        {getStatusBadge(payment.status)}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        {payment.status === 'pending' && (
                          <div className="flex gap-2">
                            <Button 
                              size="sm" 
                              onClick={() => handleApprove(payment.id)}
                              data-testid={`approve-payment-${payment.id}`}
                              className="flex items-center gap-1 bg-green-600 hover:bg-green-700"
                            >
                              <Check className="w-4 h-4" />
                              Tasdiqlash
                            </Button>
                            <Button 
                              size="sm" 
                              variant="destructive"
                              onClick={() => handleReject(payment.id)}
                              data-testid={`reject-payment-${payment.id}`}
                              className="flex items-center gap-1"
                            >
                              <X className="w-4 h-4" />
                              Rad etish
                            </Button>
                          </div>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>

        {/* Image Modal */}
        <Dialog open={showImageModal} onOpenChange={setShowImageModal}>
          <DialogContent className="max-w-3xl" data-testid="receipt-image-modal">
            <DialogHeader>
              <DialogTitle>To'lov cheki</DialogTitle>
            </DialogHeader>
            <div className="mt-4">
              {selectedImage && (
                <img src={selectedImage} alt="To'lov cheki" className="w-full rounded-lg" />
              )}
            </div>
          </DialogContent>
        </Dialog>
      </div>
    </DashboardLayout>
  );
};