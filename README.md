# Lab 10 - JWT Tokens

Flask service using JSON Web Tokens (JWT) for authentication.

- POST /login → generates JWT with user_id, jti, exp (15 min)
- POST /verify → decodes and validates the JWT
- POST /protected → requires valid JWT in Authorization header (secures the endpoint)

Uses PyJWT library. Tokens stored in payload, no server-side storage needed.

### How to run
1. python3 -m venv venv
2. source venv/bin/activate
3. pip install flask pyjwt httpx pytest pytest-flask
4. python3 my_server.py  # Port 5000, set to Public
5. python3 my-calls.py  # Demo client

### Tests
python3 -m pytest test_server.py -v  # 6 passed