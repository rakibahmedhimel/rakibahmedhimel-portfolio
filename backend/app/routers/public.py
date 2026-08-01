import hashlib
from datetime import datetime,timezone
import bleach
from fastapi import APIRouter,Depends,Request,HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session,selectinload
from ..database import get_db
from ..models import Project,SkillGroup,Experience,SiteSection,SocialLink,SiteSetting,ContactMessage,Article
from ..schemas import ContactIn
from ..rate_limit import limit
router=APIRouter(prefix="/public",tags=["public"])
@router.get("/articles")
def articles(db:Session=Depends(get_db)):return db.scalars(select(Article).where(Article.published==True).order_by(Article.order,Article.created_at.desc())).all()
@router.get("/articles/{slug}")
def article(slug:str,db:Session=Depends(get_db)):
    item=db.scalar(select(Article).where(Article.slug==slug,Article.published==True))
    if not item:raise HTTPException(404,"Article not found")
    return item
@router.get("/content")
def content(db:Session=Depends(get_db)):
    projects=db.scalars(select(Project).where(Project.published==True).options(selectinload(Project.media)).order_by(Project.order,Project.id)).all()
    groups=db.scalars(select(SkillGroup).options(selectinload(SkillGroup.skills)).order_by(SkillGroup.order)).all()
    exp=db.scalars(select(Experience).where(Experience.published==True).order_by(Experience.order)).all()
    sections={x.key:x.content for x in db.scalars(select(SiteSection).where(SiteSection.published==True))}
    project_data=[{**{c.name:getattr(p,c.name) for c in Project.__table__.columns},"media":[{"id":m.id,"url":m.url,"kind":m.kind,"alt":m.alt,"poster_url":m.poster_url,"order":m.order} for m in p.media]} for p in projects]
    revision=db.scalar(select(SiteSetting).where(SiteSetting.key=="content_revision"));content_revision=int(revision.value) if revision and revision.value.isdigit() else 0;now=datetime.now(timezone.utc).isoformat()
    return {"version":now,"updatedAt":now,"contentRevision":content_revision,"hero":sections.get("hero",{}),"about":sections.get("about",{}).get("text",""),"projects":project_data,"skill_groups":[{"name":g.name,"skills":[{"name":s.name,"level":s.level} for s in sorted(g.skills,key=lambda x:x.order)]} for g in groups],"experiences":exp,"socials":{x.platform:x.url for x in db.scalars(select(SocialLink).where(SocialLink.visible==True))},"settings":{x.key:x.value for x in db.scalars(select(SiteSetting))}}
@router.post("/contact",status_code=201)
def contact(data:ContactIn,request:Request,db:Session=Depends(get_db)):
    limit(request,"contact",4,3600)
    if data.website:return {"ok":True}
    msg=ContactMessage(name=bleach.clean(data.name,strip=True),email=str(data.email).lower(),message=bleach.clean(data.message,strip=True),ip_hash=hashlib.sha256(f"{request.client.host if request.client else ''}:portfolio".encode()).hexdigest())
    db.add(msg);db.commit();return {"ok":True,"message":"Thanks — your message has been received."}
