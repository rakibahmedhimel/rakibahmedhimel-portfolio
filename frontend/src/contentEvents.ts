const CHANNEL="portfolio-content-updates:v1";
export function announceContentChange(){
 try{const channel=new BroadcastChannel(CHANNEL);channel.postMessage({type:"content-updated",at:Date.now()});channel.close()}catch{}
 try{localStorage.setItem("portfolio-content-signal",String(Date.now()))}catch{}
}
export function subscribeContentChanges(callback:()=>void){
 let channel:BroadcastChannel|undefined;
 try{channel=new BroadcastChannel(CHANNEL);channel.onmessage=event=>{if(event.data?.type==="content-updated")callback()}}catch{}
 const storage=(event:StorageEvent)=>{if(event.key==="portfolio-content-signal")callback()};
 addEventListener("storage",storage);
 return()=>{channel?.close();removeEventListener("storage",storage)};
}
