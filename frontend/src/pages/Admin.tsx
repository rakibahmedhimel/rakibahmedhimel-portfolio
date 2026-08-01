import {useEffect,useState} from "react";
import {BarChart3,Briefcase,Eye,EyeOff,FileText,Image,Layers3,LogOut,Pencil,Plus,Settings,Sparkles,Trash2,Upload} from "lucide-react";
import {adminGet,adminProjects,adminSend,login,mediaUrl,removeProject,saveProject,uploadMedia} from "../api";
import {clearSessionToken,readSessionToken,writeSessionToken} from "../storage";
import type {Project} from "../types";

type Article={id?:number;title:string;slug:string;excerpt:string;content:string;cover_image:string;inline_images:string[];category:string;tags:string[];reading_time:number;author:string;published:boolean;featured:boolean;seo_title:string;seo_description:string;og_image:string;order:number};
type Tab="dashboard"|"projects"|"categories"|"articles"|"article_categories"|"hero"|"about"|"skills"|"experience"|"socials"|"media"|"messages"|"settings";
const blankProject:Project={title:"",slug:"",summary:"",content:"",status:"Draft",category:"Experiments",featured:false,published:false,thumbnail:"",problem:"",solution:"",architecture:"",features:[],challenges:"",learned:"",stack:[],github_url:null,live_url:null,order:0,seo_title:"",seo_description:"",media:[]};
const blankArticle:Article={title:"",slug:"",excerpt:"",content:"",cover_image:"",inline_images:[],category:"System Design",tags:[],reading_time:5,author:"Rakib Ahmed Himel",published:false,featured:false,seo_title:"",seo_description:"",og_image:"",order:0};
const navigation:[Tab,string,React.ReactNode][]=[
 ["dashboard","Dashboard",<BarChart3/>],["projects","Projects",<Briefcase/>],["categories","Project categories",<Layers3/>],
 ["articles","Articles / Methods",<FileText/>],["article_categories","Article categories",<Layers3/>],["hero","Hero · Orbit · Typewriter",<Sparkles/>],
 ["about","About content",<FileText/>],["skills","Skills",<Layers3/>],["experience","Work experience",<Briefcase/>],
 ["socials","Contact & social links",<Settings/>],["media","Media library",<Image/>],["messages","Contact submissions",<FileText/>],
 ["settings","Resume · Navigation · SEO",<Settings/>]
];

export default function Admin(){
 const[token,setToken]=useState(readSessionToken),[tab,setTab]=useState<Tab>("dashboard"),[projects,setProjects]=useState<Project[]>([]),[articles,setArticles]=useState<Article[]>([]);
 const[project,setProject]=useState<Project|null>(null),[article,setArticle]=useState<Article|null>(null),[notice,setNotice]=useState(""),[error,setError]=useState(""),[loading,setLoading]=useState(true);
 const logout=()=>{clearSessionToken();setToken("")};
 const flash=(message:string,bad=false)=>{bad?setError(message):setNotice(message);window.setTimeout(()=>{setNotice("");setError("")},3500)};
 const load=async()=>{setLoading(true);try{const[p,a]=await Promise.all([adminProjects(token),adminGet<Article[]>(token,"/articles")]);setProjects(p);setArticles(a)}catch(e){const x=e as Error&{status?:number};x.status===401||x.status===403?logout():flash(x.message,true)}finally{setLoading(false)}};
 useEffect(()=>{if(token)void load()},[token]);
 if(!token)return <Login done={t=>{writeSessionToken(t);setToken(t)}}/>;
 return <div className="admin studio">
  <aside><div className="brand"><i/>rakibvhy</div><p>CONTENT STUDIO</p><nav>{navigation.map(([key,label,icon])=><button key={key} className={tab===key?"active":""} onClick={()=>setTab(key)}>{icon}{label}</button>)}</nav><button onClick={logout}><LogOut/>Sign out</button></aside>
  <main><header><div><p>DATABASE SOURCE OF TRUTH</p><h1>{navigation.find(x=>x[0]===tab)?.[1]}</h1></div><div className="admin-avatar">rv</div></header>{notice&&<div className="toast success">✓ {notice}</div>}{error&&<div className="toast error">! {error}</div>}{loading?<div className="admin-loading">Loading live content…</div>:<View tab={tab} token={token} projects={projects} articles={articles} editProject={setProject} editArticle={setArticle} load={load} flash={flash}/>}</main>
  {project&&<ProjectForm token={token} initial={project} close={()=>setProject(null)} done={()=>{setProject(null);flash("Project persisted.");void load()}} flash={flash}/>}
  {article&&<ArticleForm token={token} initial={article} close={()=>setArticle(null)} done={()=>{setArticle(null);flash("Article persisted.");void load()}} flash={flash}/>}
 </div>
}

function View({tab,token,projects,articles,editProject,editArticle,load,flash}:{tab:Tab;token:string;projects:Project[];articles:Article[];editProject:(p:Project)=>void;editArticle:(a:Article)=>void;load:()=>void;flash:(s:string,b?:boolean)=>void}){
 const openProject=async(p:Project)=>editProject({...p,media:await adminGet<any[]>(token,`/projects/${p.id}/media`)});
 const deleteProject=async(p:Project)=>{if(p.id&&confirm(`Delete "${p.title}" permanently?`)){await removeProject(token,p.id);flash("Project deleted.");load()}};
 const deleteArticle=async(a:Article)=>{if(a.id&&confirm(`Delete "${a.title}" permanently?`)){await adminSend(token,`/articles/${a.id}`,"DELETE");flash("Article deleted.");load()}};
 if(tab==="dashboard")return <><section className="admin-cards"><Metric name="Published projects" n={projects.filter(x=>x.published).length}/><Metric name="Published articles" n={articles.filter(x=>x.published).length}/><Metric name="Drafts" n={[...projects,...articles].filter(x=>!x.published).length}/></section><Panel title="Content studio"><p>Every editor reads from and writes to FastAPI. SQL remains the source of truth.</p></Panel></>;
 if(tab==="projects")return <Panel title="Project inventory" action={<button className="button primary" onClick={()=>editProject({...blankProject})}><Plus/>New project</button>}>{projects.map(p=><Item key={p.slug} title={p.title} meta={`${p.category} · ${p.published?"Published":"Draft"}`} edit={()=>void openProject(p)} remove={()=>void deleteProject(p)}/>)}</Panel>;
 if(tab==="articles")return <Panel title="Articles and methods" action={<button className="button primary" onClick={()=>editArticle({...blankArticle})}><Plus/>New article</button>}>{articles.map(a=><Item key={a.slug} title={a.title} meta={`${a.category} · ${a.published?"Published":"Draft"}`} edit={()=>editArticle({...a})} remove={()=>void deleteArticle(a)}/>)}</Panel>;
 if(tab==="hero")return <SectionForm token={token} section="hero" title="Hero, typewriter, portrait, marquee and technology orbit" defaults={{eyebrow:"AI systems · Backend infrastructure · Automation",headline:"Engineering the logic behind intelligent ideas.",statement:"I build intelligent systems.",roles:["AI-focused Backend Developer"],typewriter_lines:["I design scalable backend architectures.","I build secure, production-ready APIs."],marquee_items:["AI SYSTEMS","BACKEND ENGINEERING","AUTOMATION","FULL-STACK PRODUCTS","SYSTEM DESIGN"],portrait_url:"/media/rakib-hero-cutout-v1.png",portrait_alt:"Rakib Ahmed Himel in formal attire",portrait_variant:"cutout",portrait_position:"50% 25%",orbit_technologies:["Python","FastAPI","JavaScript","React","PostgreSQL","Docker","OpenAI","GitHub","SQLAlchemy","REST API"]}} flash={flash}/>;
 if(tab==="about")return <SectionForm token={token} section="about" title="About content" defaults={{heading:"Code with a systems mindset.",text:"I’m a CSE graduate in Dhaka focused on backend engineering and AI-assisted products.",visible:true,order:1}} flash={flash}/>;
 if(tab==="article_categories")return <SectionForm token={token} section="article_categories" title="Article categories" defaults={{items:["System Design","Backend Engineering","AI Integration","Automation"]}} flash={flash}/>;
 if(tab==="categories")return <JsonCollection token={token} path="/project-categories" title="Project categories" flash={flash}/>;
 if(tab==="skills")return <JsonCollection token={token} path="/skills" title="Skill groups and proficiency" flash={flash}/>;
 if(tab==="experience")return <JsonCollection token={token} path="/experiences" title="Work experience" flash={flash}/>;
 if(tab==="socials")return <JsonCollection token={token} path="/socials" title="Contact and social links" flash={flash}/>;
 if(tab==="messages")return <JsonCollection token={token} path="/messages" title="Private contact submissions" flash={flash} readOnly/>;
 if(tab==="media")return <MediaLibrary token={token} flash={flash}/>;
 return <SettingsForm token={token} flash={flash}/>;
}

const Metric=({name,n}:{name:string;n:number})=><div><span>{name}</span><b>{n}</b><small>Live database records</small></div>;
function Panel({title,action,children}:{title:string;action?:React.ReactNode;children:React.ReactNode}){return <section className="admin-panel content-editor"><header><div><h2>{title}</h2><p>Changes persist after refresh and container restart.</p></div>{action}</header>{children}</section>}
function Item({title,meta,edit,remove}:{title:string;meta:string;edit:()=>void;remove:()=>void}){return <div className="studio-item"><div><b>{title}</b><small>{meta}</small></div><button onClick={edit}><Pencil/></button><button onClick={remove}><Trash2/></button></div>}

function ProjectForm({token,initial,close,done,flash}:{token:string;initial:Project;close:()=>void;done:()=>void;flash:(s:string,b?:boolean)=>void}){
 const[p,setP]=useState(initial);const set=(k:keyof Project,v:any)=>setP(x=>({...x,[k]:v}));
 const submit=async(e:React.FormEvent)=>{e.preventDefault();try{await saveProject(token,p);done()}catch(e){flash((e as Error).message,true)}};
 const upload=async(f:File,kind:"thumbnail"|"gallery")=>{try{const asset=await uploadMedia(token,f,p.title);if(kind==="thumbnail")set("thumbnail",asset.url);else if(p.id){const item:any=await adminSend(token,`/projects/${p.id}/media`,"POST",{url:asset.url,kind:"image",alt:p.title,poster_url:"",order:p.media?.length||0});set("media",[...(p.media||[]),item])}else flash("Save the project before adding gallery media.",true)}catch(e){flash((e as Error).message,true)}};
 const deleteGallery=async(id?:number)=>{if(id&&confirm("Delete this gallery item?")){await adminSend(token,`/project-media/${id}`,"DELETE");set("media",p.media?.filter(x=>x.id!==id))}};
 return <Dialog title={p.id?"Edit project":"Create project"} close={close}><form onSubmit={submit}><div className="editor-fields">
  <Field label="Title" value={p.title} set={v=>set("title",v)}/><Field label="Slug" value={p.slug} set={v=>set("slug",v)}/><Field label="Category" value={p.category} set={v=>set("category",v)}/><Field label="Status" value={p.status} set={v=>set("status",v)}/>
  <Field label="Short description" value={p.summary} set={v=>set("summary",v)} area/><Field label="Full case study" value={p.content} set={v=>set("content",v)} area/><Field label="Problem" value={p.problem} set={v=>set("problem",v)} area/><Field label="Solution" value={p.solution} set={v=>set("solution",v)} area/>
  <Field label="Architecture and system design" value={p.architecture} set={v=>set("architecture",v)} area/><Field label="Features" value={p.features.join(", ")} set={v=>set("features",csv(v))}/><Field label="Challenges" value={p.challenges} set={v=>set("challenges",v)} area/><Field label="Lessons learned" value={p.learned} set={v=>set("learned",v)} area/>
  <Field label="Technology stack" value={p.stack.join(", ")} set={v=>set("stack",csv(v))}/><Field label="Repository URL" value={p.github_url||""} set={v=>set("github_url",v||null)}/><Field label="Live demo URL" value={p.live_url||""} set={v=>set("live_url",v||null)}/><Field label="SEO title" value={p.seo_title||""} set={v=>set("seo_title",v)}/><Field label="SEO description" value={p.seo_description||""} set={v=>set("seo_description",v)} area/><Field label="Display order" value={String(p.order)} set={v=>set("order",Number(v))}/>
 </div><div className="upload-grid"><Uploader label="Upload thumbnail" onFile={f=>void upload(f,"thumbnail")}/><Uploader label="Add gallery image" onFile={f=>void upload(f,"gallery")}/></div>{p.thumbnail&&<img className="editor-preview" src={mediaUrl(p.thumbnail)} alt="Thumbnail"/>}<div className="editor-gallery">{p.media?.map(m=><figure key={m.id||m.url}><img src={mediaUrl(m.url)} alt={m.alt}/><figcaption>{m.alt}</figcaption>{m.id&&<button type="button" onClick={()=>void deleteGallery(m.id)}><Trash2/></button>}</figure>)}</div><Check label="Featured" checked={p.featured} set={v=>set("featured",v)}/><Check label="Published" checked={!!p.published} set={v=>set("published",v)}/><FormActions close={close} label="Save project"/></form></Dialog>
}

function ArticleForm({token,initial,close,done,flash}:{token:string;initial:Article;close:()=>void;done:()=>void;flash:(s:string,b?:boolean)=>void}){
 const[a,setA]=useState(initial);const set=(k:keyof Article,v:any)=>setA(x=>({...x,[k]:v}));
 const submit=async(e:React.FormEvent)=>{e.preventDefault();try{await adminSend(token,`/articles${a.id?`/${a.id}`:""}`,a.id?"PUT":"POST",a);done()}catch(e){flash((e as Error).message,true)}};
 const upload=async(f:File)=>{try{set("cover_image",(await uploadMedia(token,f,a.title)).url)}catch(e){flash((e as Error).message,true)}};
 return <Dialog title={a.id?"Edit article":"Create article"} close={close}><form onSubmit={submit}><div className="editor-fields"><Field label="Title" value={a.title} set={v=>set("title",v)}/><Field label="Slug" value={a.slug} set={v=>set("slug",v)}/><Field label="Excerpt" value={a.excerpt} set={v=>set("excerpt",v)} area/><Field label="Rich article HTML" value={a.content} set={v=>set("content",v)} area/><Field label="Category" value={a.category} set={v=>set("category",v)}/><Field label="Tags" value={a.tags.join(", ")} set={v=>set("tags",csv(v))}/><Field label="Reading minutes" value={String(a.reading_time)} set={v=>set("reading_time",Number(v))}/><Field label="Display order" value={String(a.order)} set={v=>set("order",Number(v))}/><Field label="SEO title" value={a.seo_title} set={v=>set("seo_title",v)}/><Field label="SEO description" value={a.seo_description} set={v=>set("seo_description",v)} area/></div><Uploader label="Upload cover image" onFile={f=>void upload(f)}/>{a.cover_image&&<img className="editor-preview" src={mediaUrl(a.cover_image)} alt="Cover"/>}<Check label="Featured" checked={a.featured} set={v=>set("featured",v)}/><Check label="Published" checked={a.published} set={v=>set("published",v)}/><FormActions close={close} label="Save article"/></form></Dialog>
}

function SectionForm({token,section,title,defaults,flash}:{token:string;section:string;title:string;defaults:any;flash:(s:string,b?:boolean)=>void}){
 const[value,setValue]=useState(defaults);useEffect(()=>{adminGet<any[]>(token,"/sections").then(rows=>{const found=rows.find(x=>x.key===section);if(found)setValue({...defaults,...found.content})})},[section]);
 const save=async()=>{try{await adminSend(token,`/sections/${section}`,"PUT",{content:value});flash("Published section updated.")}catch(e){flash((e as Error).message,true)}};
 const portrait=async(f:File)=>{try{const asset=await uploadMedia(token,f,"Hero portrait");setValue((x:any)=>({...x,portrait_url:asset.url}));flash("Portrait uploaded; save to activate.")}catch(e){flash((e as Error).message,true)}};
 return <Panel title={title}>{section==="hero"&&<><Uploader label="Upload / replace hero portrait" onFile={f=>void portrait(f)}/>{value.portrait_url&&<img className="editor-preview" src={mediaUrl(value.portrait_url)} alt={value.portrait_alt}/>}</>}{Object.entries(value).map(([k,v])=><Field key={k} label={k.replaceAll("_"," ")} value={Array.isArray(v)?v.join("\n"):String(v)} area={Array.isArray(v)||String(v).length>80} set={text=>setValue((x:any)=>({...x,[k]:Array.isArray(v)?text.split("\n").filter(Boolean):typeof v==="boolean"?text==="true":text}))}/>)}<button className="button primary" onClick={()=>void save()}>Save published content</button></Panel>
}

function JsonCollection({token,path,title,flash,readOnly=false}:{token:string;path:string;title:string;flash:(s:string,b?:boolean)=>void;readOnly?:boolean}){
 const[rows,setRows]=useState<any[]>([]);const load=()=>adminGet<any[]>(token,path).then(setRows);useEffect(()=>{void load()},[path]);
 const edit=async(row:any)=>{const text=prompt("Edit this database record as JSON",JSON.stringify(row,null,2));if(!text)return;try{await adminSend(token,`${path}/${row.id}`,"PUT",JSON.parse(text));await load();flash("Record updated.")}catch(e){flash((e as Error).message,true)}};
 return <Panel title={title}>{rows.length===0?<p className="empty">No records yet.</p>:rows.map((row,i)=><details key={row.id||i}><summary>{row.name||row.company||row.platform||row.email||`Record ${i+1}`}</summary><pre>{JSON.stringify(row,null,2)}</pre>{!readOnly&&<button className="button" onClick={()=>void edit(row)}>Edit record</button>}</details>)}</Panel>
}
function MediaLibrary({token,flash}:{token:string;flash:(s:string,b?:boolean)=>void}){
 const[items,setItems]=useState<any[]>([]);const load=()=>adminGet<any[]>(token,"/media").then(setItems);useEffect(()=>{void load()},[]);
 const upload=async(f:File)=>{try{await uploadMedia(token,f,f.name);await load();flash("Media uploaded.")}catch(e){flash((e as Error).message,true)}};
 const remove=async(id:number)=>{if(confirm("Delete this media permanently?")){await adminSend(token,`/media/${id}`,"DELETE");await load()}};
 return <Panel title="Media library" action={<Uploader label="Upload media" onFile={f=>void upload(f)}/>}><div className="media-grid">{items.map(x=><figure key={x.id}>{x.mime_type.startsWith("image")?<img src={mediaUrl(x.url)} alt={x.alt}/>:<div className="file-tile">{x.mime_type}</div>}<figcaption>{x.filename}<button onClick={()=>void navigator.clipboard.writeText(x.url)}>Copy URL</button><button onClick={()=>void remove(x.id)}><Trash2/></button></figcaption></figure>)}</div></Panel>
}
function SettingsForm({token,flash}:{token:string;flash:(s:string,b?:boolean)=>void}){
 const[rows,setRows]=useState<any[]>([]);useEffect(()=>{adminGet<any[]>(token,"/settings").then(setRows)},[]);
 const save=async()=>{try{await Promise.all(rows.map(x=>adminSend(token,`/settings/${x.key}`,"PUT",{value:x.value})));flash("Settings saved.")}catch(e){flash((e as Error).message,true)}};
 return <Panel title="Resume, navigation, SEO and site settings">{rows.map((x,i)=><Field key={x.id} label={x.key} value={x.value} set={v=>setRows(r=>r.map((y,j)=>j===i?{...y,value:v}:y))}/>)}<button className="button primary" onClick={()=>void save()}>Save settings</button></Panel>
}

function Dialog({title,close,children}:{title:string;close:()=>void;children:React.ReactNode}){return <div className="modal-backdrop" onMouseDown={close}><div className="modal wide" onMouseDown={e=>e.stopPropagation()}><header><h2>{title}</h2><button onClick={close}>×</button></header>{children}</div></div>}
function Field({label,value,set,area=false}:{label:string;value:string;set:(s:string)=>void;area?:boolean}){return <label>{label}{area?<textarea rows={4} value={value} onChange={e=>set(e.target.value)}/>:<input value={value} onChange={e=>set(e.target.value)}/>}</label>}
function Check({label,checked,set}:{label:string;checked:boolean;set:(b:boolean)=>void}){return <label className="check"><input type="checkbox" checked={checked} onChange={e=>set(e.target.checked)}/>{label}</label>}
function Uploader({label,onFile}:{label:string;onFile:(f:File)=>void}){return <label className="upload-box"><Upload/>{label}<input type="file" accept="image/png,image/jpeg,image/webp,video/mp4,video/webm,application/pdf" onChange={e=>e.target.files?.[0]&&onFile(e.target.files[0])}/></label>}
function FormActions({close,label}:{close:()=>void;label:string}){return <footer><button type="button" className="button ghost" onClick={close}>Cancel</button><button className="button primary">{label}</button></footer>}
const csv=(s:string)=>s.split(",").map(x=>x.trim()).filter(Boolean);
function Login({done}:{done:(t:string)=>void}){
 const[email,setEmail]=useState(""),[password,setPassword]=useState(""),[show,setShow]=useState(false),[error,setError]=useState(""),[busy,setBusy]=useState(false);
 const submit=async(e:React.FormEvent)=>{e.preventDefault();setBusy(true);setError("");try{done((await login(email.trim().toLowerCase(),password)).access_token)}catch(e){setError((e as Error).message)}finally{setBusy(false)}};
 return <main className="admin-login"><form onSubmit={submit}><div className="brand"><i/>rakibvhy</div><p>SECURE CONTENT STUDIO</p><h1>Welcome back.</h1>{error&&<div className="alert">{error}</div>}<label>Email<input type="email" required value={email} onChange={e=>setEmail(e.target.value)}/></label><label>Password<div className="password-field"><input type={show?"text":"password"} required value={password} onChange={e=>setPassword(e.target.value)}/><button type="button" onClick={()=>setShow(!show)}>{show?<EyeOff/>:<Eye/>}</button></div></label><button className="button primary" disabled={busy}>{busy?"Signing in…":"Sign in"}</button></form></main>
}
