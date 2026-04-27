
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.repository.db import get_repo
from app.service.auth import AuthService
from app.service.opa import OPAService

app = FastAPI()
security = HTTPBearer()

def get_auth(repo=Depends(get_repo)):
    return AuthService(repo)

def get_current_user(
    creds: HTTPAuthorizationCredentials = Depends(security),
    auth: AuthService = Depends(get_auth)
):
    return auth.verify_token(creds.credentials)

@app.get("/api/v1/status")
def status(user=Depends(get_current_user)):
    opa = OPAService()
    try:
        if not opa.check(user, "/api/v1/status", "GET"):
            raise HTTPException(403, "Forbidden")
    except Exception as e:
        raise HTTPException(500, detail=str(e))
    return {"status": "ok", "user": user["sub"]}
