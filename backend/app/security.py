from datetime import datetime, timedelta, timezone
import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pwdlib import PasswordHash
from sqlalchemy.orm import Session
from .config import get_settings
from .database import get_db
from .models import AdminUser
hasher=PasswordHash.recommended(); bearer=HTTPBearer()
def hash_password(value:str)->str:return hasher.hash(value)
def verify_password(value:str,hashed:str)->bool:return hasher.verify(value,hashed)
def create_token(user_id:int,kind:str,minutes:int):
    now=datetime.now(timezone.utc);return jwt.encode({"sub":str(user_id),"type":kind,"iat":now,"exp":now+timedelta(minutes=minutes)},get_settings().secret_key,algorithm="HS256")
def tokens(user_id:int):return {"access_token":create_token(user_id,"access",20),"refresh_token":create_token(user_id,"refresh",60*24*7),"token_type":"bearer"}
def decode(token:str,kind:str):
    try:
        payload=jwt.decode(token,get_settings().secret_key,algorithms=["HS256"])
        if payload.get("type")!=kind:raise ValueError()
        return int(payload["sub"])
    except Exception: raise HTTPException(401,"Invalid or expired token")
def current_admin(credentials:HTTPAuthorizationCredentials=Depends(bearer),db:Session=Depends(get_db)):
    user=db.get(AdminUser,decode(credentials.credentials,"access"))
    if not user or not user.is_active:raise HTTPException(403,"Administrator access required")
    return user
