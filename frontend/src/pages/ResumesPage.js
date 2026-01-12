import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { useAuth } from '../contexts/AuthContext';
import { DashboardLayout } from '../components/DashboardLayout';
import { Button } from '../components/ui/button';
import { Download, Search } from 'lucide-react';
import { Input } from '../components/ui/input';
import { toast } from 'sonner';

export const ResumesPage = () => {
  const { getAuthHeaders } = useAuth();
  const [resumes, setResumes] = useState([]);
  const [filteredResumes, setFilteredResumes] = useState([]);
  const [searchQuery, setSearchQuery] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchResumes();
  }, []);

  useEffect(() => {
    if (searchQuery) {
      const filtered = resumes.filter(resume => 
        resume.data.full_name?.toLowerCase().includes(searchQuery.toLowerCase()) ||
        resume.data.profession?.toLowerCase().includes(searchQuery.toLowerCase())
      );
      setFilteredResumes(filtered);
    } else {
      setFilteredResumes(resumes);
    }
  }, [searchQuery, resumes]);

  const fetchResumes = async () => {
    try {
      const API_URL = process.env.REACT_APP_BACKEND_URL;
      const response = await axios.get(`${API_URL}/api/resumes`, getAuthHeaders());
      setResumes(response.data);
      setFilteredResumes(response.data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching resumes:', error);
      setLoading(false);
    }
  };

  const downloadResume = async (resumeId, watermark = true) => {
    try {
      const API_URL = process.env.REACT_APP_BACKEND_URL;
      const response = await axios.get(
        `${API_URL}/api/resumes/${resumeId}/pdf?watermark=${watermark}`,
        {
          ...getAuthHeaders(),
          responseType: 'blob'
        }
      );
      
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `resume_${resumeId}.pdf`);
      document.body.appendChild(link);
      link.click();
      link.remove();
      
      toast.success('Resume yuklandi!');
    } catch (error) {
      console.error('Error downloading resume:', error);
      toast.error('Xatolik yuz berdi');
    }
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('uz-UZ', {
      year: 'numeric',
      month: 'long',
      day: 'numeric'
    });
  };

  return (
    <DashboardLayout>
      <div className="p-6 md:p-8 lg:p-10" data-testid="resumes-page">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-slate-900 tracking-tight" style={{ fontFamily: 'Manrope, sans-serif' }}>
            Rezyumelar
          </h1>
          <p className="text-slate-600 mt-2">Barcha yaratilgan rezyumelar</p>
        </div>

        {/* Search */}
        <div className="mb-6">
          <div className="relative max-w-md">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-slate-400" />
            <Input
              data-testid="search-resumes-input"
              placeholder="Qidirish..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="pl-10"
            />
          </div>
        </div>

        {/* Resumes Grid */}
        {loading ? (
          <div className="p-12 text-center bg-white rounded-xl border border-slate-200">
            <p className="text-slate-500">Yuklanmoqda...</p>
          </div>
        ) : filteredResumes.length === 0 ? (
          <div className="p-12 text-center bg-white rounded-xl border border-slate-200">
            <p className="text-slate-500">Rezyumelar topilmadi</p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6" data-testid="resumes-grid">
            {filteredResumes.map((resume) => (
              <div 
                key={resume.id} 
                className="bg-white rounded-xl p-6 border border-slate-200 shadow-sm hover:shadow-md transition-shadow"
                data-testid={`resume-card-${resume.id}`}
              >
                <div className="mb-4">
                  <h3 className="text-lg font-bold text-slate-900 mb-1" style={{ fontFamily: 'Manrope, sans-serif' }}>
                    {resume.data.full_name}
                  </h3>
                  <p className="text-sm text-slate-600">{resume.data.profession}</p>
                </div>

                <div className="space-y-2 mb-4 text-sm text-slate-600">
                  <div>
                    <span className="font-medium">Telefon:</span> {resume.data.phone}
                  </div>
                  <div>
                    <span className="font-medium">Email:</span> {resume.data.email}
                  </div>
                  <div>
                    <span className="font-medium">Yaratilgan:</span> {formatDate(resume.created_at)}
                  </div>
                </div>

                <div className="flex gap-2">
                  <Button 
                    size="sm" 
                    onClick={() => downloadResume(resume.id, true)}
                    data-testid={`download-watermarked-${resume.id}`}
                    className="flex-1 flex items-center justify-center gap-2"
                    variant="outline"
                  >
                    <Download className="w-4 h-4" />
                    Watermark bilan
                  </Button>
                  <Button 
                    size="sm" 
                    onClick={() => downloadResume(resume.id, false)}
                    data-testid={`download-clean-${resume.id}`}
                    className="flex-1 flex items-center justify-center gap-2"
                  >
                    <Download className="w-4 h-4" />
                    Toza
                  </Button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </DashboardLayout>
  );
};