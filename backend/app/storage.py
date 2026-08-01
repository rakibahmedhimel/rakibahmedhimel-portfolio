from pathlib import Path
from uuid import uuid4
import asyncio
from fastapi import UploadFile, HTTPException
from .config import get_settings
ROOT=Path(__file__).resolve().parents[1]/"uploads"
ALLOWED={"image/jpeg":".jpg","image/png":".png","image/webp":".webp","application/pdf":".pdf","video/mp4":".mp4","video/webm":".webm"}
async def save_upload(file:UploadFile)->tuple[str,int,str,str]:
    if file.content_type not in ALLOWED:raise HTTPException(415,"Unsupported file type")
    data=await file.read(get_settings().max_upload_mb*1024*1024+1)
    if len(data)>get_settings().max_upload_mb*1024*1024:raise HTTPException(413,"File is too large")
    name=f"{uuid4().hex}{ALLOWED[file.content_type]}";settings=get_settings()
    if settings.media_provider=="cloudinary":
        if not settings.cloudinary_url:raise HTTPException(503,"Cloud media storage is not configured")
        try:
            import cloudinary,cloudinary.uploader
            cloudinary.config(cloudinary_url=settings.cloudinary_url,secure=True)
            resource_type="video" if file.content_type.startswith("video/") else "raw" if file.content_type=="application/pdf" else "image"
            result=await asyncio.to_thread(cloudinary.uploader.upload,data,public_id=f"{settings.cloudinary_folder}/{uuid4().hex}",resource_type=resource_type)
            return result["public_id"],len(data),file.content_type,result["secure_url"]
        except Exception as exc:raise HTTPException(502,"Media upload failed") from exc
    ROOT.mkdir(parents=True,exist_ok=True);(ROOT/name).write_bytes(data)
    return name,len(data),file.content_type,f"/uploads/{name}"
def delete_upload(filename:str):
    settings=get_settings()
    if settings.media_provider=="cloudinary":
        try:
            import cloudinary,cloudinary.uploader
            cloudinary.config(cloudinary_url=settings.cloudinary_url,secure=True)
            for resource_type in ("image","video","raw"):
                result=cloudinary.uploader.destroy(filename,resource_type=resource_type,invalidate=True)
                if result.get("result")=="ok":break
        except Exception as exc:raise HTTPException(502,"Media deletion failed") from exc
        return
    safe=Path(filename).name
    if safe!=filename:raise HTTPException(400,"Invalid filename")
    path=(ROOT/safe).resolve()
    if path.parent!=ROOT.resolve():raise HTTPException(400,"Invalid path")
    if path.exists():path.unlink()
