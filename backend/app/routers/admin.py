from fastapi import APIRouter,Depends,HTTPException,UploadFile,File,Form
import bleach
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session,selectinload
from ..database import get_db
from ..models import Project,ProjectMedia,ProjectCategory,MediaAsset,ContactMessage,Article,SiteSection,SiteSetting,SocialLink,SkillGroup,Skill,Experience
from ..schemas import ProjectIn,ProjectOut,ProjectMediaIn,ProjectMediaOut,ArticleIn,ArticleOut,SectionIn,SettingIn,SocialIn
from ..security import current_admin
from ..storage import save_upload
router=APIRouter(prefix="/admin",tags=["admin"],dependencies=[Depends(current_admin)])
@router.get("/project-categories")
def project_categories(db:Session=Depends(get_db)):return db.scalars(select(ProjectCategory).order_by(ProjectCategory.order)).all()
@router.post("/project-categories",status_code=201)
def add_project_category(data:dict,db:Session=Depends(get_db)):
    obj=ProjectCategory(name=data["name"],slug=data["slug"],order=data.get("order",0));db.add(obj)
    try:db.commit()
    except IntegrityError:db.rollback();raise HTTPException(409,"Category name or slug already exists")
    db.refresh(obj);return obj
@router.put("/project-categories/{item_id}")
def save_project_category(item_id:int,data:dict,db:Session=Depends(get_db)):
    obj=db.get(ProjectCategory,item_id)
    if not obj:raise HTTPException(404,"Category not found")
    for key in ("name","slug","order"):
        if key in data:setattr(obj,key,data[key])
    db.commit();db.refresh(obj);return obj
@router.delete("/project-categories/{item_id}",status_code=204)
def delete_project_category(item_id:int,db:Session=Depends(get_db)):
    obj=db.get(ProjectCategory,item_id)
    if not obj:raise HTTPException(404,"Category not found")
    if db.scalar(select(Project).where(Project.category==obj.name)):raise HTTPException(409,"Category is still used by projects")
    db.delete(obj);db.commit()
@router.get("/articles",response_model=list[ArticleOut])
def list_articles(db:Session=Depends(get_db)):return db.scalars(select(Article).order_by(Article.order,Article.created_at.desc())).all()
@router.post("/articles",response_model=ArticleOut,status_code=201)
def create_article(data:ArticleIn,db:Session=Depends(get_db)):
    values=data.model_dump();values["content"]=bleach.clean(values["content"],tags=["p","h2","h3","ul","ol","li","strong","em","code","pre","blockquote","a","img"],attributes={"a":["href","rel"],"img":["src","alt"]},strip=True);obj=Article(**values);db.add(obj)
    try:db.commit()
    except IntegrityError:db.rollback();raise HTTPException(409,"An article with this slug already exists")
    db.refresh(obj);return obj
@router.put("/articles/{item_id}",response_model=ArticleOut)
def update_article(item_id:int,data:ArticleIn,db:Session=Depends(get_db)):
    obj=db.get(Article,item_id)
    if not obj:raise HTTPException(404,"Article not found")
    values=data.model_dump();values["content"]=bleach.clean(values["content"],tags=["p","h2","h3","ul","ol","li","strong","em","code","pre","blockquote","a","img"],attributes={"a":["href","rel"],"img":["src","alt"]},strip=True)
    for k,v in values.items():setattr(obj,k,v)
    db.commit();db.refresh(obj);return obj
@router.delete("/articles/{item_id}",status_code=204)
def delete_article(item_id:int,db:Session=Depends(get_db)):
    obj=db.get(Article,item_id)
    if not obj:raise HTTPException(404,"Article not found")
    db.delete(obj);db.commit()
@router.get("/projects",response_model=list[ProjectOut])
def projects(db:Session=Depends(get_db)):return db.scalars(select(Project).order_by(Project.order,Project.id)).all()
@router.post("/projects",response_model=ProjectOut,status_code=201)
def create(data:ProjectIn,db:Session=Depends(get_db)):
    obj=Project(**data.model_dump());db.add(obj)
    try:db.commit()
    except IntegrityError:db.rollback();raise HTTPException(409,"A project with this slug already exists")
    db.refresh(obj);return obj
@router.put("/projects/{project_id}",response_model=ProjectOut)
def update(project_id:int,data:ProjectIn,db:Session=Depends(get_db)):
    obj=db.get(Project,project_id)
    if not obj:raise HTTPException(404,"Project not found")
    for k,v in data.model_dump().items():setattr(obj,k,v)
    try:db.commit()
    except IntegrityError:db.rollback();raise HTTPException(409,"A project with this slug already exists")
    db.refresh(obj);return obj
@router.delete("/projects/{project_id}",status_code=204)
def delete(project_id:int,db:Session=Depends(get_db)):
    obj=db.get(Project,project_id)
    if not obj:raise HTTPException(404,"Project not found")
    db.delete(obj);db.commit()
@router.get("/projects/{project_id}/media",response_model=list[ProjectMediaOut])
def project_media(project_id:int,db:Session=Depends(get_db)):return db.scalars(select(ProjectMedia).where(ProjectMedia.project_id==project_id).order_by(ProjectMedia.order)).all()
@router.post("/projects/{project_id}/media",response_model=ProjectMediaOut,status_code=201)
def add_project_media(project_id:int,data:ProjectMediaIn,db:Session=Depends(get_db)):
    if not db.get(Project,project_id):raise HTTPException(404,"Project not found")
    obj=ProjectMedia(project_id=project_id,**data.model_dump());db.add(obj);db.commit();db.refresh(obj);return obj
@router.put("/project-media/{media_id}",response_model=ProjectMediaOut)
def update_project_media(media_id:int,data:ProjectMediaIn,db:Session=Depends(get_db)):
    obj=db.get(ProjectMedia,media_id)
    if not obj:raise HTTPException(404,"Project media not found")
    for k,v in data.model_dump().items():setattr(obj,k,v)
    db.commit();db.refresh(obj);return obj
@router.delete("/project-media/{media_id}",status_code=204)
def delete_project_media(media_id:int,db:Session=Depends(get_db)):
    obj=db.get(ProjectMedia,media_id)
    if not obj:raise HTTPException(404,"Project media not found")
    db.delete(obj);db.commit()
@router.get("/sections")
def sections(db:Session=Depends(get_db)):return db.scalars(select(SiteSection).order_by(SiteSection.key)).all()
@router.put("/sections/{key}")
def save_section(key:str,data:SectionIn,db:Session=Depends(get_db)):
    obj=db.scalar(select(SiteSection).where(SiteSection.key==key))
    if obj:obj.content=data.content
    else:obj=SiteSection(key=key,content=data.content,published=True);db.add(obj)
    db.commit();db.refresh(obj);return obj
@router.get("/settings")
def settings(db:Session=Depends(get_db)):return db.scalars(select(SiteSetting).order_by(SiteSetting.key)).all()
@router.put("/settings/{key}")
def save_setting(key:str,data:SettingIn,db:Session=Depends(get_db)):
    obj=db.scalar(select(SiteSetting).where(SiteSetting.key==key))
    if obj:obj.value=data.value
    else:obj=SiteSetting(key=key,value=data.value);db.add(obj)
    db.commit();db.refresh(obj);return obj
@router.get("/socials")
def socials(db:Session=Depends(get_db)):return db.scalars(select(SocialLink).order_by(SocialLink.order)).all()
@router.post("/socials")
def add_social(data:SocialIn,db:Session=Depends(get_db)):
    obj=SocialLink(**data.model_dump());db.add(obj)
    try:db.commit()
    except IntegrityError:db.rollback();raise HTTPException(409,"Social platform already exists")
    db.refresh(obj);return obj
@router.put("/socials/{item_id}")
def save_social(item_id:int,data:SocialIn,db:Session=Depends(get_db)):
    obj=db.get(SocialLink,item_id)
    if not obj:raise HTTPException(404,"Social link not found")
    for k,v in data.model_dump().items():setattr(obj,k,v)
    db.commit();db.refresh(obj);return obj
@router.delete("/socials/{item_id}",status_code=204)
def delete_social(item_id:int,db:Session=Depends(get_db)):
    obj=db.get(SocialLink,item_id)
    if not obj:raise HTTPException(404,"Social link not found")
    db.delete(obj);db.commit()
@router.get("/skills")
def skills(db:Session=Depends(get_db)):
    groups=db.scalars(select(SkillGroup).options(selectinload(SkillGroup.skills)).order_by(SkillGroup.order)).all()
    return [{"id":g.id,"name":g.name,"order":g.order,"skills":[{"id":s.id,"name":s.name,"level":s.level,"order":s.order} for s in sorted(g.skills,key=lambda x:x.order)]} for g in groups]
@router.put("/skills/{skill_id}")
def save_skill(skill_id:int,data:dict,db:Session=Depends(get_db)):
    if "skills" in data:
        group=db.get(SkillGroup,skill_id)
        if not group:raise HTTPException(404,"Skill group not found")
        group.name=data.get("name",group.name);group.order=data.get("order",group.order)
        for item in data["skills"]:
            skill=db.get(Skill,item.get("id")) if item.get("id") else None
            if skill and skill.group_id==group.id:
                skill.name=item.get("name",skill.name);skill.level=item.get("level",skill.level);skill.order=item.get("order",skill.order)
        db.commit();return {"ok":True}
    obj=db.get(Skill,skill_id)
    if not obj:raise HTTPException(404,"Skill not found")
    for key in ("name","level","order"):
        if key in data:setattr(obj,key,data[key])
    db.commit();db.refresh(obj);return obj
@router.get("/experiences")
def experiences(db:Session=Depends(get_db)):return db.scalars(select(Experience).order_by(Experience.order)).all()
@router.put("/experiences/{item_id}")
def save_experience(item_id:int,data:dict,db:Session=Depends(get_db)):
    obj=db.get(Experience,item_id)
    if not obj:raise HTTPException(404,"Experience not found")
    for key in ("company","role","type","period","bullets","order","published"):
        if key in data:setattr(obj,key,data[key])
    db.commit();db.refresh(obj);return obj
@router.post("/media",status_code=201)
async def upload(file:UploadFile=File(...),alt:str=Form(""),db:Session=Depends(get_db)):
    name,size,mime,url=await save_upload(file);obj=MediaAsset(filename=name,url=url,size=size,mime_type=mime,alt=alt);db.add(obj);db.commit();db.refresh(obj);return obj
@router.get("/media")
def media(db:Session=Depends(get_db)):return db.scalars(select(MediaAsset).order_by(MediaAsset.created_at.desc())).all()
@router.delete("/media/{item_id}",status_code=204)
def delete_media(item_id:int,db:Session=Depends(get_db)):
    obj=db.get(MediaAsset,item_id)
    if not obj:raise HTTPException(404,"Media not found")
    from ..storage import delete_upload
    delete_upload(obj.filename);db.delete(obj);db.commit()
@router.get("/messages")
def messages(db:Session=Depends(get_db)):return db.scalars(select(ContactMessage).order_by(ContactMessage.created_at.desc()).limit(100)).all()
