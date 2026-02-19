import requests
import json

BASE_URL = "http://localhost:5000/api"

print("Testing Academic Intelligence System Backend...")
print("=" * 50)

# Test 1: Login
print("\n1. Testing Login...")
try:
    response = requests.post(f"{BASE_URL}/auth/login", 
                            json={"username": "admin", "password": "admin123"})
    if response.status_code == 200:
        data = response.json()
        token = data['token']
        print(f"✓ Login successful! Role: {data['role']}")
        
        # Test 2: Get Students
        print("\n2. Testing Get Students...")
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{BASE_URL}/students", headers=headers)
        if response.status_code == 200:
            students = response.json()
            print(f"✓ Retrieved {len(students)} students")
            
            if students:
                # Test 3: Get Student Analytics
                print("\n3. Testing Student Analytics...")
                student_id = students[0]['id']
                response = requests.get(f"{BASE_URL}/students/{student_id}/analytics", 
                                       headers=headers)
                if response.status_code == 200:
                    analytics = response.json()
                    print(f"✓ Analytics for {analytics['student_name']}")
                    print(f"  - Average: {analytics['overall']['average']}%")
                    print(f"  - Risk Level: {analytics['overall']['risk_level']}")
                    print(f"  - Subjects: {len(analytics['subjects'])}")
                else:
                    print(f"✗ Analytics failed: {response.status_code}")
        else:
            print(f"✗ Get students failed: {response.status_code}")
    else:
        print(f"✗ Login failed: {response.status_code}")
        print(f"  Response: {response.text}")
except Exception as e:
    print(f"✗ Error: {e}")
    print("\nMake sure the backend server is running:")
    print("  cd backend")
    print("  venv\\Scripts\\python app.py")

print("\n" + "=" * 50)
print("Test complete!")
