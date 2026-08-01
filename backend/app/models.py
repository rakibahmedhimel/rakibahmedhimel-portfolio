from datetime import datetime
from sqlalchemy import Boolean, DateTime, ForeignKey, Index, Integer, JSON, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .database import Base

class Timestamp:
    created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now())
    updated_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
class AdminUser(Timestamp,Base):
    __tablename__="admin_users";id:Mapped[int]=mapped_column(primary_key=True);email:Mapped[str]=mapped_column(String(255),unique=True,index=True);password_hash:Mapped[str]=mapped_column(String(255));is_active:Mapped[bool]=mapped_column(Boolean,default=True)
class ProjectCategory(Timestamp,Base):
    __tablename__="project_categories";id:Mapped[int]=mapped_column(primary_key=True);name:Mapped[str]=mapped_column(String(100),unique=True);slug:Mapped[str]=mapped_column(String(100),unique=True);order:Mapped[int]=mapped_column(Integer,default=0)
class Project(Timestamp,Base):
    __tablename__="projects";id:Mapped[int]=mapped_column(primary_key=True);title:Mapped[str]=mapped_column(String(200));slug:Mapped[str]=mapped_column(String(200),unique=True,index=True);summary:Mapped[str]=mapped_column(Text);content:Mapped[str]=mapped_column(Text,default="");status:Mapped[str]=mapped_column(String(30),default="Draft",index=True);category:Mapped[str]=mapped_column(String(100),index=True);featured:Mapped[bool]=mapped_column(Boolean,default=False,index=True);thumbnail:Mapped[str]=mapped_column(String(500),default="");problem:Mapped[str]=mapped_column(Text,default="");solution:Mapped[str]=mapped_column(Text,default="");architecture:Mapped[str]=mapped_column(Text,default="");features:Mapped[list]=mapped_column(JSON,default=list);challenges:Mapped[str]=mapped_column(Text,default="");learned:Mapped[str]=mapped_column(Text,default="");stack:Mapped[list]=mapped_column(JSON,default=list);github_url:Mapped[str|None]=mapped_column(String(500));live_url:Mapped[str|None]=mapped_column(String(500));start_date:Mapped[str|None]=mapped_column(String(30));end_date:Mapped[str|None]=mapped_column(String(30));order:Mapped[int]=mapped_column(Integer,default=0);seo_title:Mapped[str]=mapped_column(String(200),default="");seo_description:Mapped[str]=mapped_column(String(300),default="");published:Mapped[bool]=mapped_column(Boolean,default=True)
    media:Mapped[list["ProjectMedia"]]=relationship(cascade="all, delete-orphan",back_populates="project")
class ProjectMedia(Timestamp,Base):
    __tablename__="project_media";id:Mapped[int]=mapped_column(primary_key=True);project_id:Mapped[int]=mapped_column(ForeignKey("projects.id",ondelete="CASCADE"),index=True);url:Mapped[str]=mapped_column(String(500));kind:Mapped[str]=mapped_column(String(20));alt:Mapped[str]=mapped_column(String(300),default="");poster_url:Mapped[str]=mapped_column(String(500),default="");order:Mapped[int]=mapped_column(Integer,default=0);project:Mapped[Project]=relationship(back_populates="media")
class SkillGroup(Timestamp,Base):
    __tablename__="skill_groups";id:Mapped[int]=mapped_column(primary_key=True);name:Mapped[str]=mapped_column(String(120),unique=True);order:Mapped[int]=mapped_column(Integer,default=0);skills:Mapped[list["Skill"]]=relationship(cascade="all, delete-orphan",back_populates="group")
class Skill(Timestamp,Base):
    __tablename__="skills";id:Mapped[int]=mapped_column(primary_key=True);name:Mapped[str]=mapped_column(String(120),unique=True);level:Mapped[str]=mapped_column(String(30));order:Mapped[int]=mapped_column(Integer,default=0);group_id:Mapped[int]=mapped_column(ForeignKey("skill_groups.id"));group:Mapped[SkillGroup]=relationship(back_populates="skills")
class Experience(Timestamp,Base):
    __tablename__="experiences";id:Mapped[int]=mapped_column(primary_key=True);company:Mapped[str]=mapped_column(String(200));role:Mapped[str]=mapped_column(String(200));type:Mapped[str]=mapped_column(String(100));period:Mapped[str]=mapped_column(String(100));bullets:Mapped[list]=mapped_column(JSON,default=list);order:Mapped[int]=mapped_column(Integer,default=0);published:Mapped[bool]=mapped_column(Boolean,default=True)
class SiteSection(Timestamp,Base):
    __tablename__="site_sections";id:Mapped[int]=mapped_column(primary_key=True);key:Mapped[str]=mapped_column(String(100),unique=True);content:Mapped[dict]=mapped_column(JSON,default=dict);published:Mapped[bool]=mapped_column(Boolean,default=True)
class SocialLink(Timestamp,Base):
    __tablename__="social_links";id:Mapped[int]=mapped_column(primary_key=True);platform:Mapped[str]=mapped_column(String(80),unique=True);url:Mapped[str]=mapped_column(String(500),default="");order:Mapped[int]=mapped_column(Integer,default=0);visible:Mapped[bool]=mapped_column(Boolean,default=True)
class ContactMessage(Timestamp,Base):
    __tablename__="contact_messages";id:Mapped[int]=mapped_column(primary_key=True);name:Mapped[str]=mapped_column(String(120));email:Mapped[str]=mapped_column(String(255),index=True);message:Mapped[str]=mapped_column(Text);ip_hash:Mapped[str]=mapped_column(String(64),index=True);is_read:Mapped[bool]=mapped_column(Boolean,default=False)
class MediaAsset(Timestamp,Base):
    __tablename__="media_assets";id:Mapped[int]=mapped_column(primary_key=True);filename:Mapped[str]=mapped_column(String(255),unique=True);url:Mapped[str]=mapped_column(String(500));mime_type:Mapped[str]=mapped_column(String(100));size:Mapped[int]=mapped_column(Integer);alt:Mapped[str]=mapped_column(String(300),default="")
class SiteSetting(Timestamp,Base):
    __tablename__="site_settings";id:Mapped[int]=mapped_column(primary_key=True);key:Mapped[str]=mapped_column(String(120),unique=True);value:Mapped[str]=mapped_column(Text,default="")
class Article(Timestamp,Base):
    __tablename__="articles";id:Mapped[int]=mapped_column(primary_key=True);title:Mapped[str]=mapped_column(String(220));slug:Mapped[str]=mapped_column(String(220),unique=True,index=True);excerpt:Mapped[str]=mapped_column(Text);content:Mapped[str]=mapped_column(Text);cover_image:Mapped[str]=mapped_column(String(500),default="");inline_images:Mapped[list]=mapped_column(JSON,default=list);category:Mapped[str]=mapped_column(String(100),index=True);tags:Mapped[list]=mapped_column(JSON,default=list);reading_time:Mapped[int]=mapped_column(Integer,default=5);author:Mapped[str]=mapped_column(String(120),default="Rakib Ahmed Himel");published:Mapped[bool]=mapped_column(Boolean,default=False,index=True);featured:Mapped[bool]=mapped_column(Boolean,default=False);seo_title:Mapped[str]=mapped_column(String(220),default="");seo_description:Mapped[str]=mapped_column(String(320),default="");og_image:Mapped[str]=mapped_column(String(500),default="");order:Mapped[int]=mapped_column(Integer,default=0)
Index("ix_projects_order_title",Project.order,Project.title)
