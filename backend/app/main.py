import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from .config import get_settings
from .database import SessionLocal
from .models import SiteSetting
from sqlalchemy import select
from .routers import auth,public,admin
from .storage import ROOT
logging.basicConfig(level=logging.INFO,format="%(asctime)s %(levelname)s %(name)s %(message)s")
settings=get_settings()
if settings.environment=="production" and (len(settings.secret_key)<32 or settings.secret_key=="development-only-change-me"):
    raise RuntimeError("SECRET_KEY must be a fixed, random value of at least 32 characters in production")
if settings.media_provider=="local":ROOT.mkdir(parents=True,exist_ok=True)
app=FastAPI(title="Rakib Portfolio API",version="1.0.0",docs_url="/api/docs",openapi_url="/api/openapi.json")
app.add_middleware(CORSMiddleware,allow_origins=[x.strip() for x in settings.frontend_origins.split(",")],allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
app.add_middleware(TrustedHostMiddleware,allowed_hosts=[x.strip() for x in settings.trusted_hosts.split(",")])
@app.middleware("http")
async def cache_and_revision(request,call_next):
    response=await call_next(request);path=request.url.path
    if path.startswith(("/api/v1/admin/","/api/v1/auth/")):response.headers["Cache-Control"]="no-store"
    elif path=="/api/v1/public/content":
        response.headers["Cache-Control"]="no-cache, must-revalidate";response.headers["Pragma"]="no-cache"
    elif path.startswith("/uploads/"):response.headers["Cache-Control"]="public, max-age=31536000, immutable"
    if path.startswith("/api/v1/admin/") and request.method in {"POST","PUT","PATCH","DELETE"} and response.status_code<400:
        with SessionLocal() as db:
            revision=db.scalar(select(SiteSetting).where(SiteSetting.key=="content_revision"))
            if revision:revision.value=str(int(revision.value or "0")+1)
            else:db.add(SiteSetting(key="content_revision",value="1"))
            db.commit()
    response.headers.setdefault("X-Content-Type-Options","nosniff")
    response.headers.setdefault("X-Frame-Options","DENY")
    response.headers.setdefault("Referrer-Policy","strict-origin-when-cross-origin")
    response.headers.setdefault("Permissions-Policy","camera=(), microphone=(), geolocation=()")
    if settings.environment=="production":response.headers.setdefault("Strict-Transport-Security","max-age=31536000; includeSubDomains")
    return response
app.include_router(public.router,prefix="/api/v1");app.include_router(auth.router,prefix="/api/v1");app.include_router(admin.router,prefix="/api/v1")
if settings.media_provider=="local":app.mount("/uploads",StaticFiles(directory=ROOT),name="uploads")
@app.get("/health",include_in_schema=False)
@app.get("/api/v1/health")
def health():return {"status":"ok"}
@app.exception_handler(Exception)
async def unhandled(_,exc):logging.exception("Unhandled API error",exc_info=exc);return JSONResponse({"detail":"An unexpected error occurred","code":"internal_error"},500)
