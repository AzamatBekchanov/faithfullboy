from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

class PaymentStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"

class UserBase(BaseModel):
    telegram_id: int
    username: Optional[str] = None
    first_name: Optional[str] = None
    
class User(UserBase):
    model_config = ConfigDict(extra="ignore")
    id: str
    created_at: str

class UserCreate(UserBase):
    pass

class ResumeData(BaseModel):
    full_name: str
    phone: str
    email: str
    profession: str
    skills: str
    experience: str
    education: str
    languages: str
    additional: Optional[str] = None

class ResumeBase(BaseModel):
    user_id: str
    data: ResumeData
    watermarked: bool = True
    
class Resume(ResumeBase):
    model_config = ConfigDict(extra="ignore")
    id: str
    pdf_url: Optional[str] = None
    created_at: str

class ResumeCreate(ResumeBase):
    pass

class PaymentBase(BaseModel):
    user_id: str
    resume_id: str
    amount: float
    receipt_image: Optional[str] = None
    
class Payment(PaymentBase):
    model_config = ConfigDict(extra="ignore")
    id: str
    status: PaymentStatus = PaymentStatus.PENDING
    created_at: str
    processed_at: Optional[str] = None

class PaymentCreate(PaymentBase):
    pass

class SettingsBase(BaseModel):
    bot_token: Optional[str] = None
    admin_telegram_id: Optional[str] = None
    payment_card: Optional[str] = None
    resume_price: float = 15000.0
    api_key: Optional[str] = None

class Settings(SettingsBase):
    model_config = ConfigDict(extra="ignore")
    id: str
    updated_at: str

class SettingsUpdate(BaseModel):
    bot_token: Optional[str] = None
    admin_telegram_id: Optional[str] = None
    payment_card: Optional[str] = None
    resume_price: Optional[float] = None
    api_key: Optional[str] = None

class AdminUser(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str
    username: str
    created_at: str

class AdminCreate(BaseModel):
    username: str
    password: str

class LoginRequest(BaseModel):
    username: str
    password: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class AnalyticsStats(BaseModel):
    total_users: int
    total_resumes: int
    total_payments: int
    total_revenue: float
    approved_payments: int
    pending_payments: int

class DailyStats(BaseModel):
    date: str
    users: int
    resumes: int
    revenue: float