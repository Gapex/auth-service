
import jwt, uuid
from datetime import datetime, timedelta, timezone
from fastapi import HTTPException
from app.models.models import Token

SECRET_KEY = "28a2cce1e025800884b738c2373925a782afd41c673fdf54cca73a3a5b0adb6d"
ALGORITHM = "HS256"

class AuthService:
    def __init__(self, repo):
        self.repo = repo

    def create_token(self, user, expire_days=None):
        jti = str(uuid.uuid4())
        payload = {
            "sub": user.username,
            "roles": [r.name for r in user.roles],
            "jti": jti,
            "iat": datetime.now(timezone.utc)
        }
        exp = None
        if expire_days:
            exp = datetime.now(timezone.utc) + timedelta(days=expire_days)
            payload["exp"] = exp

        token_str = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
        t = Token(jti=jti, token=token_str, user_id=user.id, expires_at=exp)
        self.repo.save_token(t)
        return token_str

    def verify_token(self, token):
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        except Exception:
            raise HTTPException(401, "Invalid token")

        db_token = self.repo.get_token(token)
        if not db_token or db_token.revoked:
            raise HTTPException(401, "Token invalid")

        return payload
