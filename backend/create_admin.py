import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from auth import get_password_hash
import os
from dotenv import load_dotenv
import uuid
from datetime import datetime, timezone

load_dotenv()

async def create_admin():
    mongo_url = os.environ['MONGO_URL']
    db_name = os.environ['DB_NAME']
    
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
    
    # Check if admin exists
    existing = await db.admin_users.find_one({"username": "admin"})
    
    if existing:
        print("Admin user already exists")
        return
    
    admin_data = {
        "id": str(uuid.uuid4()),
        "username": "admin",
        "password_hash": get_password_hash("admin123"),
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    
    await db.admin_users.insert_one(admin_data)
    print("Admin user created successfully!")
    print("Username: admin")
    print("Password: admin123")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(create_admin())
