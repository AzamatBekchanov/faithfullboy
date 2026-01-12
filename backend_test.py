import requests
import sys
import json
from datetime import datetime

class SaaSPlatformTester:
    def __init__(self, base_url="https://jobprepuz.preview.emergentagent.com"):
        self.base_url = base_url
        self.token = None
        self.tests_run = 0
        self.tests_passed = 0
        self.failed_tests = []

    def run_test(self, name, method, endpoint, expected_status, data=None, headers=None):
        """Run a single API test"""
        url = f"{self.base_url}/{endpoint}"
        test_headers = {'Content-Type': 'application/json'}
        
        if self.token:
            test_headers['Authorization'] = f'Bearer {self.token}'
        
        if headers:
            test_headers.update(headers)

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=test_headers, timeout=30)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=test_headers, timeout=30)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=test_headers, timeout=30)

            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                try:
                    return success, response.json()
                except:
                    return success, {}
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                print(f"   Response: {response.text[:200]}...")
                self.failed_tests.append({
                    "test": name,
                    "endpoint": endpoint,
                    "expected": expected_status,
                    "actual": response.status_code,
                    "response": response.text[:200]
                })
                return False, {}

        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            self.failed_tests.append({
                "test": name,
                "endpoint": endpoint,
                "error": str(e)
            })
            return False, {}

    def test_login(self, username="admin", password="admin123"):
        """Test admin login"""
        success, response = self.run_test(
            "Admin Login",
            "POST",
            "api/auth/login",
            200,
            data={"username": username, "password": password}
        )
        if success and 'access_token' in response:
            self.token = response['access_token']
            print(f"   Token obtained: {self.token[:20]}...")
            return True
        return False

    def test_dashboard_stats(self):
        """Test analytics stats endpoint"""
        success, response = self.run_test(
            "Dashboard Analytics Stats",
            "GET",
            "api/analytics/stats",
            200
        )
        if success:
            required_fields = ['total_users', 'total_resumes', 'total_payments', 'total_revenue']
            for field in required_fields:
                if field not in response:
                    print(f"   ⚠️  Missing field: {field}")
                    return False
            print(f"   Stats: Users={response.get('total_users')}, Resumes={response.get('total_resumes')}, Revenue={response.get('total_revenue')}")
        return success

    def test_daily_stats(self):
        """Test daily analytics endpoint"""
        success, response = self.run_test(
            "Daily Analytics Stats",
            "GET",
            "api/analytics/daily",
            200
        )
        if success and isinstance(response, list):
            print(f"   Daily stats count: {len(response)}")
            if len(response) > 0:
                sample = response[0]
                required_fields = ['date', 'users', 'resumes', 'revenue']
                for field in required_fields:
                    if field not in sample:
                        print(f"   ⚠️  Missing field in daily stats: {field}")
                        return False
        return success

    def test_settings_get(self):
        """Test get settings"""
        success, response = self.run_test(
            "Get Settings",
            "GET",
            "api/settings",
            200
        )
        if success:
            required_fields = ['bot_token', 'admin_telegram_id', 'payment_card', 'resume_price', 'api_key']
            for field in required_fields:
                if field not in response:
                    print(f"   ⚠️  Missing field: {field}")
                    return False
            print(f"   Resume price: {response.get('resume_price')}")
        return success

    def test_settings_update(self):
        """Test update settings"""
        test_data = {
            "bot_token": "test_token_123",
            "admin_telegram_id": "123456789",
            "payment_card": "8600 1234 5678 9012",
            "resume_price": 15000.0,
            "api_key": "test_api_key"
        }
        success, response = self.run_test(
            "Update Settings",
            "PUT",
            "api/settings",
            200,
            data=test_data
        )
        if success:
            print(f"   Updated settings successfully")
        return success

    def test_users_list(self):
        """Test get users list"""
        success, response = self.run_test(
            "Get Users List",
            "GET",
            "api/users",
            200
        )
        if success and isinstance(response, list):
            print(f"   Users count: {len(response)}")
        return success

    def test_payments_list(self):
        """Test get payments list"""
        success, response = self.run_test(
            "Get Payments List",
            "GET",
            "api/payments",
            200
        )
        if success and isinstance(response, list):
            print(f"   Payments count: {len(response)}")
        return success

    def test_resumes_list(self):
        """Test get resumes list"""
        success, response = self.run_test(
            "Get Resumes List",
            "GET",
            "api/resumes",
            200
        )
        if success and isinstance(response, list):
            print(f"   Resumes count: {len(response)}")
        return success

    def test_create_user(self):
        """Test create user"""
        test_user = {
            "telegram_id": 987654321,
            "username": "test_user",
            "first_name": "Test User"
        }
        success, response = self.run_test(
            "Create User",
            "POST",
            "api/users",
            200,
            data=test_user
        )
        if success and 'id' in response:
            print(f"   Created user ID: {response['id']}")
            return response['id']
        return None

    def test_create_resume(self, user_id):
        """Test create resume"""
        if not user_id:
            print("   Skipping resume creation - no user ID")
            return None
            
        test_resume = {
            "user_id": user_id,
            "data": {
                "full_name": "Test User",
                "phone": "+998901234567",
                "email": "test@example.com",
                "profession": "Software Developer",
                "skills": "Python, JavaScript, React",
                "experience": "2 yil tajriba",
                "education": "Oliy ta'lim",
                "languages": "O'zbek, Ingliz",
                "additional": "Qo'shimcha ma'lumot"
            },
            "watermarked": True
        }
        success, response = self.run_test(
            "Create Resume",
            "POST",
            "api/resumes",
            200,
            data=test_resume
        )
        if success and 'id' in response:
            print(f"   Created resume ID: {response['id']}")
            return response['id']
        return None

    def test_create_payment(self, user_id, resume_id):
        """Test create payment"""
        if not user_id or not resume_id:
            print("   Skipping payment creation - missing user or resume ID")
            return None
            
        test_payment = {
            "user_id": user_id,
            "resume_id": resume_id,
            "amount": 15000.0,
            "receipt_image": "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQEAYABgAAD/2wBDAAEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQH/2wBDAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQH/wAARCAABAAEDASIAAhEBAxEB/8QAFQABAQAAAAAAAAAAAAAAAAAAAAv/xAAUEAEAAAAAAAAAAAAAAAAAAAAA/8QAFQEBAQAAAAAAAAAAAAAAAAAAAAX/xAAUEQEAAAAAAAAAAAAAAAAAAAAA/9oADAMBAAIRAxEAPwA/8A"
        }
        success, response = self.run_test(
            "Create Payment",
            "POST",
            "api/payments",
            200,
            data=test_payment
        )
        if success and 'id' in response:
            print(f"   Created payment ID: {response['id']}")
            return response['id']
        return None

    def test_payment_approve(self, payment_id):
        """Test approve payment"""
        if not payment_id:
            print("   Skipping payment approval - no payment ID")
            return False
            
        success, response = self.run_test(
            "Approve Payment",
            "PUT",
            f"api/payments/{payment_id}/approve",
            200
        )
        return success

    def test_payment_reject(self, payment_id):
        """Test reject payment"""
        if not payment_id:
            print("   Skipping payment rejection - no payment ID")
            return False
            
        success, response = self.run_test(
            "Reject Payment",
            "PUT",
            f"api/payments/{payment_id}/reject",
            200
        )
        return success

def main():
    print("🚀 Starting SaaS Platform Backend API Tests")
    print("=" * 60)
    
    tester = SaaSPlatformTester()
    
    # Test authentication first
    if not tester.test_login():
        print("\n❌ Authentication failed - stopping tests")
        print(f"\n📊 Final Results: {tester.tests_passed}/{tester.tests_run} tests passed")
        return 1

    # Test all endpoints
    print("\n📊 Testing Dashboard & Analytics...")
    tester.test_dashboard_stats()
    tester.test_daily_stats()
    
    print("\n⚙️  Testing Settings...")
    tester.test_settings_get()
    tester.test_settings_update()
    
    print("\n👥 Testing Users...")
    tester.test_users_list()
    user_id = tester.test_create_user()
    
    print("\n📄 Testing Resumes...")
    tester.test_resumes_list()
    resume_id = tester.test_create_resume(user_id)
    
    print("\n💳 Testing Payments...")
    tester.test_payments_list()
    payment_id = tester.test_create_payment(user_id, resume_id)
    
    if payment_id:
        # Create another payment to test rejection
        payment_id_2 = tester.test_create_payment(user_id, resume_id)
        tester.test_payment_approve(payment_id)
        tester.test_payment_reject(payment_id_2)
    
    # Print final results
    print("\n" + "=" * 60)
    print(f"📊 Final Results: {tester.tests_passed}/{tester.tests_run} tests passed")
    
    if tester.failed_tests:
        print("\n❌ Failed Tests:")
        for test in tester.failed_tests:
            print(f"   - {test['test']}: {test.get('error', f'Status {test.get(\"actual\")} != {test.get(\"expected\")}')}")
    
    success_rate = (tester.tests_passed / tester.tests_run) * 100 if tester.tests_run > 0 else 0
    print(f"\n✅ Success Rate: {success_rate:.1f}%")
    
    return 0 if success_rate >= 80 else 1

if __name__ == "__main__":
    sys.exit(main())