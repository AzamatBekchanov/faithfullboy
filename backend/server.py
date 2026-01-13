from fastapi import FastAPI, APIRouter, Depends, HTTPException, status, UploadFile, File
from fastapi.responses import Response
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from datetime import datetime, timezone
import uuid
from typing import List, Optional
import base64

from models import (
    User, UserCreate, Resume, ResumeCreate, Payment, PaymentCreate,
    Settings, SettingsUpdate, AdminUser, AdminCreate, LoginRequest, LoginResponse,
    AnalyticsStats, DailyStats, PaymentStatus, ResumeData
)
from auth import get_password_hash, verify_password, create_access_token, verify_token
from pdf_generator_creative import generate_resume_pdf
from ai_service import generate_resume_content

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app
app = FastAPI()
api_router = APIRouter(prefix="/api")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Auth endpoints
@api_router.post("/auth/register", response_model=AdminUser)
async def register_admin(admin: AdminCreate):
    """Register new admin user"""
    # Check if admin already exists
    existing = await db.admin_users.find_one({"username": admin.username}, {"_id": 0})
    if existing:
        raise HTTPException(status_code=400, detail="Admin allaqachon mavjud")
    
    admin_dict = {
        "id": str(uuid.uuid4()),
        "username": admin.username,
        "password_hash": get_password_hash(admin.password),
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    
    await db.admin_users.insert_one(admin_dict)
    return AdminUser(id=admin_dict["id"], username=admin_dict["username"], created_at=admin_dict["created_at"])

@api_router.post("/auth/login", response_model=LoginResponse)
async def login(login_data: LoginRequest):
    """Login admin user"""
    admin = await db.admin_users.find_one({"username": login_data.username}, {"_id": 0})
    if not admin or not verify_password(login_data.password, admin["password_hash"]):
        raise HTTPException(status_code=401, detail="Login yoki parol noto'g'ri")
    
    access_token = create_access_token(data={"sub": admin["username"]})
    return LoginResponse(access_token=access_token)

# Settings endpoints
@api_router.get("/settings", response_model=Settings)
async def get_settings(username: str = Depends(verify_token)):
    """Get current settings"""
    settings = await db.settings.find_one({}, {"_id": 0})
    if not settings:
        # Create default settings
        settings = {
            "id": str(uuid.uuid4()),
            "bot_token": "",
            "admin_telegram_id": "",
            "payment_card": "",
            "resume_price": 15000.0,
            "api_key": "",
            "updated_at": datetime.now(timezone.utc).isoformat()
        }
        await db.settings.insert_one(settings)
    return Settings(**settings)

@api_router.put("/settings", response_model=Settings)
async def update_settings(settings_update: SettingsUpdate, username: str = Depends(verify_token)):
    """Update settings"""
    settings = await db.settings.find_one({}, {"_id": 0})
    
    if not settings:
        settings = {
            "id": str(uuid.uuid4()),
            "bot_token": "",
            "admin_telegram_id": "",
            "payment_card": "",
            "resume_price": 15000.0,
            "api_key": "",
            "updated_at": datetime.now(timezone.utc).isoformat()
        }
    
    # Update only provided fields
    update_data = settings_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        if value is not None:
            settings[key] = value
    
    settings["updated_at"] = datetime.now(timezone.utc).isoformat()
    
    await db.settings.update_one({}, {"$set": settings}, upsert=True)
    return Settings(**settings)

# Users endpoints
@api_router.get("/users", response_model=List[User])
async def get_users(skip: int = 0, limit: int = 50, username: str = Depends(verify_token)):
    """Get all users with pagination"""
    if limit > 100:
        limit = 100
    users = await db.users.find({}, {"_id": 0}).sort("created_at", -1).skip(skip).limit(limit).to_list(limit)
    return [User(**user) for user in users]

@api_router.post("/users", response_model=User)
async def create_user(user: UserCreate):
    """Create new user"""
    # Check if user exists
    existing = await db.users.find_one({"telegram_id": user.telegram_id}, {"_id": 0})
    if existing:
        return User(**existing)
    
    user_dict = user.model_dump()
    user_dict["id"] = str(uuid.uuid4())
    user_dict["created_at"] = datetime.now(timezone.utc).isoformat()
    
    await db.users.insert_one(user_dict)
    return User(**user_dict)

# Resumes endpoints
@api_router.get("/resumes", response_model=List[Resume])
async def get_resumes(skip: int = 0, limit: int = 50, username: str = Depends(verify_token)):
    """Get all resumes with pagination"""
    if limit > 100:
        limit = 100
    resumes = await db.resumes.find({}, {"_id": 0}).sort("created_at", -1).skip(skip).limit(limit).to_list(limit)
    return [Resume(**resume) for resume in resumes]

@api_router.post("/resumes", response_model=Resume)
async def create_resume(resume: ResumeCreate):
    """Create new resume with AI-enhanced content"""
    resume_dict = resume.model_dump()
    
    # Use AI to enhance the resume content
    try:
        ai_enhanced_content = await generate_resume_content(resume_dict["data"])
        # Store both original and AI-enhanced version
        resume_dict["data"]["ai_enhanced"] = ai_enhanced_content
    except Exception as e:
        logger.error(f"AI enhancement failed: {e}")
        # Continue without AI enhancement if it fails
        resume_dict["data"]["ai_enhanced"] = None
    
    resume_dict["id"] = str(uuid.uuid4())
    resume_dict["created_at"] = datetime.now(timezone.utc).isoformat()
    resume_dict["pdf_url"] = None
    
    await db.resumes.insert_one(resume_dict)
    return Resume(**resume_dict)

@api_router.get("/resumes/{resume_id}/pdf")
async def get_resume_pdf(resume_id: str, watermark: bool = True):
    """Generate and return PDF for a resume with AI-enhanced content"""
    resume = await db.resumes.find_one({"id": resume_id}, {"_id": 0})
    if not resume:
        raise HTTPException(status_code=404, detail="Resume topilmadi")
    
    # Generate PDF with AI-enhanced content if available
    resume_data = resume["data"]
    
    # If AI enhanced content exists, use it for the PDF
    # Otherwise, fall back to original data
    pdf_bytes = generate_resume_pdf(resume_data, add_watermark=watermark)
    
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f"attachment; filename=resume_{resume_id}.pdf"
        }
    )

# Payments endpoints
@api_router.get("/payments", response_model=List[Payment])
async def get_payments(skip: int = 0, limit: int = 50, username: str = Depends(verify_token)):
    """Get all payments with pagination"""
    if limit > 100:
        limit = 100
    # Exclude receipt_image from list query for performance
    payments = await db.payments.find({}, {"_id": 0}).sort("created_at", -1).skip(skip).limit(limit).to_list(limit)
    return [Payment(**payment) for payment in payments]

@api_router.post("/payments", response_model=Payment)
async def create_payment(payment: PaymentCreate):
    """Create new payment"""
    payment_dict = payment.model_dump()
    payment_dict["id"] = str(uuid.uuid4())
    payment_dict["status"] = PaymentStatus.PENDING
    payment_dict["created_at"] = datetime.now(timezone.utc).isoformat()
    payment_dict["processed_at"] = None
    
    await db.payments.insert_one(payment_dict)
    return Payment(**payment_dict)

@api_router.put("/payments/{payment_id}/approve")
async def approve_payment(payment_id: str):
    """Approve payment and send clean PDF to user"""
    payment = await db.payments.find_one({"id": payment_id}, {"_id": 0})
    if not payment:
        raise HTTPException(status_code=404, detail="To'lov topilmadi")
    
    # Update payment status
    await db.payments.update_one(
        {"id": payment_id},
        {"$set": {
            "status": PaymentStatus.APPROVED,
            "processed_at": datetime.now(timezone.utc).isoformat()
        }}
    )
    
    # Get resume and user info
    resume = await db.resumes.find_one({"id": payment["resume_id"]}, {"_id": 0})
    if not resume:
        return {"message": "To'lov tasdiqlandi, lekin resume topilmadi", "payment_id": payment_id}
    
    user_id = payment["user_id"]
    resume_id = payment["resume_id"]
    
    # Try to send PDF via Telegram bot if bot is configured
    bot_token = os.getenv('BOT_TOKEN')
    if bot_token:
        try:
            import httpx
            
            # Get clean PDF
            pdf_bytes = generate_resume_pdf(resume["data"], add_watermark=False)
            
            # Send via Telegram Bot API directly
            telegram_api_url = f"https://api.telegram.org/bot{bot_token}/sendDocument"
            
            files = {
                'document': ('resume_professional.pdf', pdf_bytes, 'application/pdf')
            }
            data = {
                'chat_id': user_id,
                'caption': '✅ To\'lovingiz tasdiqlandi!\n\nWatermarksiz professional resume tayyor. E\'tiboringiz uchun rahmat!'
            }
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(telegram_api_url, files=files, data=data)
                
            if response.status_code == 200:
                logger.info(f"Clean PDF sent to user {user_id} via Telegram")
                return {
                    "message": "To'lov tasdiqlandi va PDF yuborildi",
                    "payment_id": payment_id,
                    "pdf_sent": True
                }
            else:
                logger.error(f"Failed to send PDF via Telegram: {response.text}")
                return {
                    "message": "To'lov tasdiqlandi, lekin PDF yuborishda xatolik",
                    "payment_id": payment_id,
                    "pdf_sent": False,
                    "error": response.text
                }
        except Exception as e:
            logger.error(f"Error sending PDF via Telegram: {e}")
            return {
                "message": "To'lov tasdiqlandi, lekin PDF yuborishda xatolik",
                "payment_id": payment_id,
                "pdf_sent": False,
                "error": str(e)
            }
    
    return {
        "message": "To'lov tasdiqlandi",
        "payment_id": payment_id,
        "user_id": user_id,
        "resume_id": resume_id
    }

@api_router.put("/payments/{payment_id}/reject")
async def reject_payment(payment_id: str):
    """Reject payment (for bot use)"""
    payment = await db.payments.find_one({"id": payment_id}, {"_id": 0})
    if not payment:
        raise HTTPException(status_code=404, detail="To'lov topilmadi")
    
    await db.payments.update_one(
        {"id": payment_id},
        {"$set": {
            "status": PaymentStatus.REJECTED,
            "processed_at": datetime.now(timezone.utc).isoformat()
        }}
    )
    
    return {"message": "To'lov rad etildi", "payment_id": payment_id}

@api_router.post("/payments/upload-receipt")
async def upload_receipt(file: UploadFile = File(...)):
    """Upload payment receipt image"""
    contents = await file.read()
    base64_encoded = base64.b64encode(contents).decode('utf-8')
    
    return {"receipt_image": f"data:image/jpeg;base64,{base64_encoded}"}

# Analytics endpoints
@api_router.get("/analytics/stats", response_model=AnalyticsStats)
async def get_analytics_stats(username: str = Depends(verify_token)):
    """Get analytics statistics"""
    total_users = await db.users.count_documents({})
    total_resumes = await db.resumes.count_documents({})
    total_payments = await db.payments.count_documents({})
    approved_payments = await db.payments.count_documents({"status": PaymentStatus.APPROVED})
    pending_payments = await db.payments.count_documents({"status": PaymentStatus.PENDING})
    
    # Calculate total revenue using aggregation
    pipeline = [
        {"$match": {"status": PaymentStatus.APPROVED}},
        {"$group": {"_id": None, "total": {"$sum": "$amount"}}}
    ]
    result = await db.payments.aggregate(pipeline).to_list(1)
    total_revenue = result[0]["total"] if result else 0
    
    return AnalyticsStats(
        total_users=total_users,
        total_resumes=total_resumes,
        total_payments=total_payments,
        total_revenue=total_revenue,
        approved_payments=approved_payments,
        pending_payments=pending_payments
    )

@api_router.get("/analytics/daily", response_model=List[DailyStats])
async def get_daily_stats(username: str = Depends(verify_token)):
    """Get daily statistics for last 7 days using aggregation"""
    from datetime import timedelta
    
    stats = []
    for i in range(6, -1, -1):
        date = datetime.now(timezone.utc) - timedelta(days=i)
        date_start = date.replace(hour=0, minute=0, second=0, microsecond=0).isoformat()
        date_end = date.replace(hour=23, minute=59, second=59, microsecond=999999).isoformat()
        
        users_count = await db.users.count_documents({
            "created_at": {"$gte": date_start, "$lte": date_end}
        })
        
        resumes_count = await db.resumes.count_documents({
            "created_at": {"$gte": date_start, "$lte": date_end}
        })
        
        # Use aggregation for revenue calculation
        pipeline = [
            {
                "$match": {
                    "created_at": {"$gte": date_start, "$lte": date_end},
                    "status": PaymentStatus.APPROVED
                }
            },
            {"$group": {"_id": None, "total": {"$sum": "$amount"}}}
        ]
        result = await db.payments.aggregate(pipeline).to_list(1)
        revenue = result[0]["total"] if result else 0
        
        stats.append(DailyStats(
            date=date.strftime("%Y-%m-%d"),
            users=users_count,
            resumes=resumes_count,
            revenue=revenue
        ))
    
    return stats

# Include router
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()