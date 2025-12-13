import httpx

URL = "http://localhost:5000"  
print("1. Health check")
print(httpx.get(f"{URL}/health").json())

print("\n2. Login → get JWT")
login_data = {"user_id": "ems23015"}
r = httpx.post(f"{URL}/login", json=login_data)
print(r.json())
token = r.json()["token"]

print("\n3. Verify correct token")
verify_data = {"token": token}
print(httpx.post(f"{URL}/verify", json=verify_data).json())

print("\n4. Access protected with correct token")
headers = {"Authorization": f"Bearer {token}"}
print(httpx.post(f"{URL}/protected", headers=headers).json())

print("\n5. Access protected with WRONG token (should fail)")
bad_headers = {"Authorization": "Bearer fake-token"}
print(httpx.post(f"{URL}/protected", headers=bad_headers).json())