import type { Content } from "./types";
import { cacheEnvelopeSchema,contentSchema } from "./content/schema";
export const PUBLIC_CACHE_KEY="portfolio-public:v3";
const LEGACY_KEYS=["portfolio-content","portfolio-public:v1","portfolio-public:v2"];
export function clearPortfolioCache(){
 try{[PUBLIC_CACHE_KEY,...LEGACY_KEYS].forEach(k=>localStorage.removeItem(k))}catch{/* storage can be unavailable */}
}
export function readPublicCache(fallback:Content):Content{
 try{
  LEGACY_KEYS.forEach(k=>localStorage.removeItem(k));
  const raw=localStorage.getItem(PUBLIC_CACHE_KEY);
  if(!raw)return fallback;
  const parsed=cacheEnvelopeSchema.safeParse(JSON.parse(raw));
  if(!parsed.success){localStorage.removeItem(PUBLIC_CACHE_KEY);return fallback}
  return parsed.data.data;
 }catch{try{localStorage.removeItem(PUBLIC_CACHE_KEY)}catch{}return fallback}
}
export function writePublicCache(value:unknown){
 const valid=contentSchema.safeParse(value);if(!valid.success)return false;
 try{
  const text=JSON.stringify({schemaVersion:3,contentRevision:valid.data.contentRevision,savedAt:new Date().toISOString(),data:valid.data});
  if(text.length>750_000)return false;
  localStorage.setItem(PUBLIC_CACHE_KEY,text);return true;
 }catch{return false}
}
export function readSessionToken(){
 try{return sessionStorage.getItem("portfolio-admin-token")||""}catch{return ""}
}
export function writeSessionToken(token:string){try{sessionStorage.setItem("portfolio-admin-token",token);return true}catch{return false}}
export function clearSessionToken(){try{sessionStorage.removeItem("portfolio-admin-token")}catch{}}
