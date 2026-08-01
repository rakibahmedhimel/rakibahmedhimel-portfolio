import { useEffect,useState } from "react";
const defaults=["I design scalable backend architectures.","I build secure, production-ready APIs.","I turn AI ideas into practical software products.","I design reliable database models and system workflows.","I approach software with system-design thinking."];
export default function Typewriter({lines=defaults}:{lines?:string[]}){
 const safeLines=lines.length?lines:defaults;const [line,setLine]=useState(0);const [count,setCount]=useState(0);const [deleting,setDeleting]=useState(false);
 useEffect(()=>{if(matchMedia("(prefers-reduced-motion: reduce)").matches||document.visibilityState!=="visible")return;const text=safeLines[line%safeLines.length];let delay=deleting?25:48;if(!deleting&&count===text.length)delay=1800;if(deleting&&count===0)delay=250;const id=setTimeout(()=>{if(!deleting&&count===text.length)setDeleting(true);else if(deleting&&count===0){setDeleting(false);setLine(x=>(x+1)%safeLines.length)}else setCount(x=>x+(deleting?-1:1))},delay);return()=>clearTimeout(id)},[count,deleting,line,safeLines]);
 return <p className="typewriter" aria-label={safeLines.join(" ")}><span aria-hidden="true">{safeLines[line%safeLines.length].slice(0,count)}</span><i aria-hidden="true"/></p>
}
