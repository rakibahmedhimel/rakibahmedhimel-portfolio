const defaults=[["Py","Python"],["FA","FastAPI"],["JS","JavaScript"],["Re","React"],["PG","PostgreSQL"],["Dk","Docker"],["AI","OpenAI"],["Git","GitHub"],["SA","SQLAlchemy"],["API","REST architecture"]];
export default function Orb({technologies}:{technologies?:string[]}){
 const tech=technologies?.map(name=>[name.replace(/[^A-Za-z]/g,"").slice(0,3),name])||defaults;
 return <div className="orb-wrap" aria-label="Technology orbit"><div className="orbit-rings"/><div className="tech-orbit">{tech.map(([short,name],i)=><a href="/#skills" title={name} aria-label={name} style={{"--i":i} as React.CSSProperties} key={name}><b>{short}</b><span>{name}</span></a>)}</div><div className="core"><div/><strong>rakibvhy</strong><small>SYSTEM DESIGN</small></div><div className="scan"/><ul className="orbit-fallback">{tech.map(([,name])=><li key={name}>{name}</li>)}</ul></div>
}
