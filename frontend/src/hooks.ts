import { useQuery } from "@tanstack/react-query";
import { useEffect } from "react";
import { getContent } from "./api";
import { snapshot } from "./content/snapshot";
import type { Content } from "./types";
import { contentSchema } from "./content/schema";
import { readPublicCache,writePublicCache } from "./storage";
import { subscribeContentChanges } from "./contentEvents";
export function useContent(){
  const initial:Content=readPublicCache(snapshot);
  const query=useQuery({queryKey:["content"],queryFn:async()=>{const raw=await getContent();const fresh=contentSchema.parse(raw);writePublicCache(fresh);return fresh},initialData:initial,retry:1,staleTime:0,refetchOnMount:"always",refetchOnWindowFocus:"always",refetchOnReconnect:"always"});
  useEffect(()=>subscribeContentChanges(()=>{void query.refetch()}),[query.refetch]);
  useEffect(()=>{const refresh=()=>{if(document.visibilityState==="visible")void query.refetch()};document.addEventListener("visibilitychange",refresh);return()=>document.removeEventListener("visibilitychange",refresh)},[query.refetch]);
  return query;
}
