from pydantic import BaseModel, EmailStr, Field, HttpUrl, ConfigDict, field_validator
class LoginIn(BaseModel): email:EmailStr; password:str=Field(min_length=8,max_length=128)
class TokenOut(BaseModel): access_token:str; refresh_token:str; token_type:str="bearer"
class ContactIn(BaseModel):
    name:str=Field(min_length=2,max_length=120);email:EmailStr;message:str=Field(min_length=10,max_length=2000);website:str|None=None
class ProjectIn(BaseModel):
    title:str=Field(min_length=2,max_length=200);slug:str=Field(pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$");summary:str=Field(min_length=5,max_length=1000);content:str="";status:str="Draft";category:str="Experiments";featured:bool=False;published:bool=False;thumbnail:str="";problem:str="";solution:str="";architecture:str="";features:list[str]=[];challenges:str="";learned:str="";stack:list[str]=[];github_url:str|None=None;live_url:str|None=None;start_date:str|None=None;end_date:str|None=None;order:int=0;seo_title:str="";seo_description:str=""
    @field_validator("github_url","live_url")
    @classmethod
    def valid_url(cls,v):
        if v and not v.startswith(("https://","http://")): raise ValueError("must be a public HTTP(S) URL")
        return v
class ProjectOut(ProjectIn):
    id:int;model_config=ConfigDict(from_attributes=True)
class ProjectMediaIn(BaseModel):
    url:str=Field(min_length=1,max_length=500);kind:str=Field(pattern=r"^(image|video|external_video)$");alt:str=Field(default="",max_length=300);poster_url:str="";order:int=0
class ProjectMediaOut(ProjectMediaIn):
    id:int;project_id:int;model_config=ConfigDict(from_attributes=True)
class SectionIn(BaseModel): content:dict
class SettingIn(BaseModel): value:str=Field(max_length=5000)
class SocialIn(BaseModel): platform:str=Field(min_length=1,max_length=80);url:str=Field(max_length=500);visible:bool=True;order:int=0
class ArticleIn(BaseModel):
    title:str=Field(min_length=2,max_length=220);slug:str=Field(pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$");excerpt:str=Field(min_length=10,max_length=1000);content:str=Field(min_length=10);cover_image:str="";inline_images:list[str]=[];category:str="System Design";tags:list[str]=[];reading_time:int=Field(default=5,ge=1,le=120);author:str="Rakib Ahmed Himel";published:bool=False;featured:bool=False;seo_title:str="";seo_description:str="";og_image:str="";order:int=0
class ArticleOut(ArticleIn):
    id:int;model_config=ConfigDict(from_attributes=True)
