import { useEffect,useState } from "react";
import { ArrowUpRight,Menu,X } from "lucide-react";
import { Link,useLocation } from "react-router-dom";
const links=[["Home","home"],["Work","work"],["Skills","skills"],["About","about"],["Methods","methods"],["Experience","experience"],["Contact","contact"]];
export default function Header(){
 const [compact,setCompact]=useState(false);const [open,setOpen]=useState(false);const [active,setActive]=useState("home");const location=useLocation();
 useEffect(()=>{const scroll=()=>setCompact(scrollY>35);scroll();addEventListener("scroll",scroll,{passive:true});return()=>removeEventListener("scroll",scroll)},[]);
 useEffect(()=>{if(location.pathname!=="/")return;const obs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)setActive(e.target.id)}),{rootMargin:"-40% 0px -55%"});links.forEach(([,id])=>{const el=document.getElementById(id);if(el)obs.observe(el)});return()=>obs.disconnect()},[location.pathname]);
 return <header className={`nav floating ${compact?"compact":""}`}><Link to="/" className="brand" aria-label="rakibvhy home"><i/>rakibvhy</Link><nav className={open?"open":""} aria-label="Primary">{links.map(([label,id])=><a className={active===id?"active":""} onClick={()=>setOpen(false)} href={location.pathname==="/"?`#${id}`:`/#${id}`} key={id}>{label}</a>)}</nav><a className="nav-cta" href="/#contact">Let’s talk <ArrowUpRight size={16}/></a><button className="mobile-toggle" aria-expanded={open} aria-label="Toggle menu" onClick={()=>setOpen(!open)}>{open?<X/>:<Menu/>}</button></header>
}
