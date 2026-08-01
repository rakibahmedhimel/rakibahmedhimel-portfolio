import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sqlalchemy import select
from app.config import get_settings
from app.database import Base,engine,SessionLocal
from app.models import AdminUser,Project,SkillGroup,Skill,Experience,SiteSection,SocialLink,SiteSetting,ProjectCategory
from app.security import hash_password
Base.metadata.create_all(engine)
projects=[
("AutoLead — Lead Generation SaaS","autolead","A lead research and extraction workflow spanning authenticated projects, jobs, companies, deduplication, and spreadsheet delivery.","Automation","In development",["FastAPI","PostgreSQL","React","Firecrawl","n8n"]),
("Social Media Application","social-media-application","A full-stack social platform with protected routes, profiles, posts, comments, likes, and pagination.","Full-Stack Demos","Completed",["FastAPI","PostgreSQL","React","JWT"]),
("Student Batch Group System","student-batch-group-system","A private batch community with UUID joining, announcements, member administration, posts, likes, and comments.","Backend Systems","Completed",["FastAPI","SQLAlchemy","React","UUID"]),
("Book Question-Answering RAG System","book-rag-system","A planned retrieval system for asking questions about books with passage-level references.","AI Works","Planned",["RAG","OpenAI API","Python"]),
("AI Exercise Trainer","ai-exercise-trainer","Pose-aware feedback for push-ups, squats, and planks using computer vision and ML concepts.","Computer Vision","Prototype",["MediaPipe","OpenCV","Random Forest","TensorFlow"]),
("Vehicle Speed & License Plate System","vehicle-speed-license-plate","Vehicle detection, tracking, speed estimation, and planned OCR-assisted plate recognition.","Computer Vision","In development",["YOLOv8","OpenCV","Object Tracking"]),
("Machine Learning Study Projects","machine-learning-projects","House-price, Titanic survival, heart-disease, and loan-approval prediction studies.","Data and ML","Completed",["Scikit-learn","Pandas","NumPy","Jupyter"])]
skill_groups={"Backend & APIs":["Python","FastAPI","REST APIs","JWT authentication","SQLAlchemy","Alembic","Pydantic","CRUD architecture"],"Databases":["PostgreSQL","SQLite","Schema design","Migrations","Data validation"],"Frontend & full stack":["React","Vite","JavaScript","HTML","CSS","Responsive UI"],"AI, ML & vision":["OpenAI API","Prompt engineering","RAG concepts","Scikit-learn","OpenCV","YOLOv8","MediaPipe"],"Automation & data":["Firecrawl","n8n","Google Sheets","Pandas","NumPy","Excel"],"Tools & deployment":["Git","GitHub","Docker","Postman","Render","Vercel"]}
with SessionLocal() as db:
 s=get_settings()
 if not db.scalar(select(AdminUser).where(AdminUser.email==s.admin_email.lower())):db.add(AdminUser(email=s.admin_email.lower(),password_hash=hash_password(s.admin_password)))
 for cat in sorted(set(x[3] for x in projects)):
  if not db.scalar(select(ProjectCategory).where(ProjectCategory.name==cat)):db.add(ProjectCategory(name=cat,slug=cat.lower().replace(" ","-")))
 for i,(title,slug,summary,category,status,stack) in enumerate(projects):
  if not db.scalar(select(Project).where(Project.slug==slug)):db.add(Project(title=title,slug=slug,summary=summary,content=summary,category=category,status=status,stack=stack,featured=i<6,order=i,problem="A practical workflow needs dependable data and clear user interactions.",solution="A modular, validated application turns the workflow into maintainable software.",architecture="API-first services with typed contracts, relational persistence, and a responsive client.",challenges="Keeping data consistent across connected product flows.",learned="Clear models and incremental validation reduce complexity."))
 for gi,(name,names) in enumerate(skill_groups.items()):
  group=db.scalar(select(SkillGroup).where(SkillGroup.name==name))
  if not group:
   group=SkillGroup(name=name,order=gi);db.add(group);db.flush()
   for si,n in enumerate(names):
    if not db.scalar(select(Skill).where(Skill.name==n)):db.add(Skill(name=n,level="Hands-on" if gi<3 else "Working knowledge",order=si,group_id=group.id))
 if not db.scalar(select(Experience)):
  db.add(Experience(company="Torkiva Inc.",role="Business Development & Software Development Intern",type="Remote · Part-time internship",period="Current",bullets=["Supporting software development activities","Working with backend and automation technologies","Business and lead research","Assisting with technical product workflows","Learning production-oriented development practices"]))
 values={"hero":{"eyebrow":"AI systems · Backend infrastructure · Automation","statement":"I build intelligent backend systems, AI-assisted applications, automation workflows, and practical machine-learning products.","roles":["AI-focused Backend Developer","Full-Stack Developer","Prompt Engineer","AI/ML Practitioner"]},"about":{"text":"I’m a CSE graduate in Dhaka focused on backend engineering, AI-assisted products, automation, APIs, databases, and production-oriented application development."}}
 for key,value in values.items():
  if not db.scalar(select(SiteSection).where(SiteSection.key==key)):db.add(SiteSection(key=key,content=value))
 for platform,url in {"github":"https://github.com/rakibahmedhimel","facebook":"https://www.facebook.com/rakibvhy/","linkedin":"","email":"mailto:rakib.himel.39@gmail.com","whatsapp":"https://wa.me/8801521729372"}.items():
  if not db.scalar(select(SocialLink).where(SocialLink.platform==platform)):db.add(SocialLink(platform=platform,url=url,visible=platform!="linkedin"))
 for key,value in {"location":"Dhaka, Bangladesh","email":"rakib.himel.39@gmail.com","phone":"+8801521729372","resume_url":"","content_revision":"1"}.items():
  if not db.scalar(select(SiteSetting).where(SiteSetting.key==key)):db.add(SiteSetting(key=key,value=value))
 db.commit();print(f"Seed complete. Admin: {s.admin_email}")
