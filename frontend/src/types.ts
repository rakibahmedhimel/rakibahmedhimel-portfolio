export type Project = {
  id?: number; title: string; slug: string; summary: string; content: string; status: string;
  category: string; featured: boolean; published?: boolean; thumbnail: string; problem: string; solution: string;
  architecture: string; features: string[]; challenges: string; learned: string; stack: string[];
  github_url: string | null; live_url: string | null; start_date?: string | null; end_date?: string | null;
  order: number; seo_title?: string; seo_description?: string; media?: {id?:number;url:string;kind:string;alt:string;poster_url?:string;order:number}[];
};
export type SkillGroup = { name: string; skills: { name: string; level: string }[] };
export type Experience = { company: string; role: string; type: string; period: string; bullets: string[] };
export type Content = {
  version: string; contentRevision:number; updatedAt?:string; hero: { eyebrow: string; statement: string; roles: string[]; headline?:string;typewriter_lines?:string[];marquee_items?:string[];portrait_url?:string;portrait_alt?:string;portrait_variant?:string;portrait_position?:string;orbit_technologies?:string[] };
  about: string; projects: Project[]; skill_groups: SkillGroup[]; experiences: Experience[];
  socials: Record<string,string>; settings: Record<string,string>;
};
