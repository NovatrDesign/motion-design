const fs=require('fs'),cp=require('child_process');
const W='D:/AEC-Video/work/',B='D:/AEC-Video/AfterFX/build/',CL='D:/AEC-Video/softwares yt downloads/';
const frames=require(W+'frames.json');const EXT=require(B+'ext.json'),CUES=require(B+'cues.json'),GREYS=require(B+'greys.json'),COVERS=require(B+'covers.json'),SCRIMS=require(B+'scrims.json'),CROPS=require(B+'crops.json');
const ALIAS={F2:'V1-10_navisworks_federated-model',F3:'V1-10_navisworks_clash-duct-beam',F4:'V1-11_acc_issue-on-clash',F5a:'V2-11_xfigura_sketch-to-render',F5b:'V2-11_chatgpt_model-to-render',F5c:'V2-11_midjourney_concept-grid'};
const ts=s=>{const p=s.split(':').map(Number);return p.length==2?p[0]*60+p[1]:p[0]*3600+p[1]*60+p[2]};
const picks={};for(const l of fs.readFileSync(W+'picks.tsv','utf8').trim().split(/\r?\n/)){const [sec,file,i,o,st,key]=l.split('\t');picks[key]={file:CL+(file==='V2_23 ChatGPT images.mp4'?'_ae/V2_23 ChatGPT images (h264).mp4':file),in:ts(i),out:ts(o)};}
const probe={};const miss=[];
const out={};
for(const V of ['V1','V2']){const m=require(B+'map_'+V+'.json');const fr=frames.filter(f=>f.v===V).sort((a,b)=>a.t-b.t);
 const vo=[1,2,3].map(i=>'D:/AEC-Video/VO final/vid'+V[1]+'/vid'+V[1]+'_part'+i).map(f=>fs.existsSync(f+' (novatr fixed).wav')?f+' (novatr fixed).wav':f+'.mp3');
 const res=m.res.map(r=>{const id=r.name.split(' · ')[0];const f=fr.find(x=>x.name.split(' · ')[0]===id);
  for(const L of r.L){if(L.k!=='video')continue;const k=ALIAS[L.key]||L.key;const p=picks[k];if(!p){miss.push(V+' '+id+' '+L.key);continue;}
   L.file=p.file;L.in=p.in;L.out=p.out;const x=EXT[id+'|'+L.key];if(x){L.in=x.in;L.out=x.out;L.loop=!!x.loop;if(x.file)L.file=x.file;}const cr=CROPS[id+'|'+L.key];if(cr)L.crop=cr;}
  for(const L of r.L)if(L.file&&L.k!=='video')L.file=B+L.file;
  return {id,cues:CUES[id]||null,greys:GREYS[id]||null,covers:COVERS[id]||null,scrimX:SCRIMS[id]||1,t:f.t,name:r.name,full:r.full,L:r.L};}).sort((a,b)=>a.t-b.t);
 const voDur=vo.map(f=>+cp.execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',f]).toString().trim());out[V]={vo,voDur,frames:res};}
// probe clips
for(const k in picks){const f=picks[k].file;if(probe[f])continue;try{probe[f]=cp.execFileSync('ffprobe',['-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate:format=duration','-of','csv=p=0',f]).toString().trim().replace(/\r?\n/,' | ');}catch(e){probe[f]='ERR'}}
console.log('missing',miss);console.log(probe);
out.outro='D:/AEC-Video/AfterFX/outro/CLOSING_FINAL NOVATR LOGO MP4_Horizontal.mp4';fs.writeFileSync(B+'data.jsx','var DATA='+JSON.stringify(out)+';');
for(const V in out)console.log(V,out[V].frames.length,out[V].frames.map(f=>f.id+'@'+f.t).slice(0,3).join(' '));
