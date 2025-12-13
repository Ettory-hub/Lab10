from flask import Flask, request, jsonify
import jwt
import datetime
import uuid

app = Flask(__name__)

SECRET_KEY = "secret" 

def _get_data():
    data = request.get_json(silent=True)
    if isinstance(data, dict):
        return data
    return request.form.to_dict() if request.form else {}

@app.get("/health")
def health():
    return jsonify(ok=True)

@app.get("/")
def index():
    return jsonify(ok=True, routes=["/health", "/login", "/verify", "/protected"])

@app.post("/login")
def login():
    data = _get_data()
    user_id = data.get("user_id")
    if not user_id:
        return jsonify(ok=False, error="Missing 'user_id'"), 400

    try:
        payload = {
            "jti": str(uuid.uuid4()),
            "user_id": user_id,
            "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=15)
        }
        token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
        return jsonify(ok=True, token=token)
    except Exception as e:
        return jsonify(ok=False, error=str(e)), 500

@app.post("/verify")
def verify():
    data = _get_data()
    token = data.get("token")
    if not token:
        return jsonify(ok=False, valid=False, error="Missing 'token'"), 400

    try:
        decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return jsonify(ok=True, valid=True, payload=decoded)
    except jwt.ExpiredSignatureError:
        return jsonify(ok=True, valid=False, error="Token expired")
    except jwt.InvalidTokenError:
        return jupytext(ok=True, valid=False, error="Invalid token")
    except Exception as e:
        return jsonify(ok=False, error=str(e)), 500

@app.post("/protected")
def protected():
    auth = request.authorization
    token = request.headers.get("Authorization", "").replace("Bearer ", "") or _get_data().get("token")

    if not token:
        return jsonify(ok=False, error="Missing token"), 401

    try:
        jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return jsonify(ok=True, message="Protected content: You are authorized!")
    except jwt.ExpiredSignatureError:
        return jsonify(ok=False, error="Token expired"), 401
    except jwt.InvalidTokenError:
        return jsonify(ok=False, error="Invalid token"), 401
    except Exception as e:
        return jsonify(ok=False, error=str(e)), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)