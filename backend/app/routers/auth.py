from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import AdminUser
from ..rate_limit import limit
from ..schemas import LoginIn, TokenOut
from ..security import verify_password,tokens,decode
router=APIRouter(prefix="/auth",tags=["auth"]);bearer=HTTPBearer()
@router.post("/login",response_model=TokenOut)
def login(data:LoginIn,request:Request,db:Session=Depends(get_db)):
    limit(request,"login",8,60);email=str(data.email).strip().lower();user=db.scalar(select(AdminUser).where(AdminUser.email==email))
    if not user or not verify_password(data.password,user.password_hash):raise HTTPException(401,"Invalid credentials")
    return tokens(user.id)
@router.post("/refresh",response_model=TokenOut)
def refresh(credentials:HTTPAuthorizationCredentials=Depends(bearer),db:Session=Depends(get_db)):
    user=db.get(AdminUser,decode(credentials.credentials,"refresh"))
    if not user or not user.is_active:raise HTTPException(403,"Account disabled")
    return tokens(user.id)
