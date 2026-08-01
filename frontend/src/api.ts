import type { Content, Project } from "./types";
import { announceContentChange } from "./contentEvents";
const BASE = import.meta.env.VITE_API_URL || (import.meta.env.DEV ? "http://localhost:8000/api/v1" : "/api/v1");
const json = async <T>(path:string, options?:RequestInit):Promise<T> => {
  const res=await fetch(`${BASE}${path}`,{...options,cache:path==="/public/content"?"no-store":options?.cache,headers:{"Content-Type":"application/json",...(options?.headers||{})}});
  if(!res.ok){const error=new Error((await res.json().catch(()=>({}))).detail || "Request failed") as Error&{status:number};error.status=res.status;throw error}
  return res.json();
};
export const getContent=()=>json<Content>("/public/content");
export const sendContact=(body:unknown)=>json("/public/contact",{method:"POST",body:JSON.stringify(body)});
export const login=(email:string,password:string)=>json<{access_token:string;refresh_token:string}>("/auth/login",{method:"POST",body:JSON.stringify({email,password})});
export const adminProjects=(token:string)=>json<Project[]>("/admin/projects",{headers:{Authorization:`Bearer ${token}`}});
export const saveProject=async(token:string,project:Project)=>{const result=await json<Project>(`/admin/projects${project.id?`/${project.id}`:""}`,{method:project.id?"PUT":"POST",headers:{Authorization:`Bearer ${token}`},body:JSON.stringify(project)});announceContentChange();return result};
export const removeProject=async(token:string,id:number)=>{const result=await json(`/admin/projects/${id}`,{method:"DELETE",headers:{Authorization:`Bearer ${token}`}});announceContentChange();return result};
export const adminGet=<T>(token:string,path:string)=>json<T>(`/admin${path}`,{headers:{Authorization:`Bearer ${token}`}});
export const adminSend=async<T>(token:string,path:string,method:string,body?:unknown)=>{const result=await json<T>(`/admin${path}`,{method,headers:{Authorization:`Bearer ${token}`},body:body===undefined?undefined:JSON.stringify(body)});if(method!=="GET")announceContentChange();return result};
export async function uploadMedia(token:string,file:File,alt=""){
 const form=new FormData();form.append("file",file);form.append("alt",alt);
 const res=await fetch(`${BASE}/admin/media`,{method:"POST",headers:{Authorization:`Bearer ${token}`},body:form});
 if(!res.ok)throw new Error((await res.json().catch(()=>({}))).detail||"Upload failed");const result=await res.json();announceContentChange();return result;
}
export const publicArticles=()=>json<any[]>("/public/articles");
export const publicArticle=(slug:string)=>json<any>(`/public/articles/${slug}`);
export const mediaUrl=(url:string)=>url.startsWith("/uploads")?`${BASE.replace(/\/api\/v1$/,"")}${url}`:url;
