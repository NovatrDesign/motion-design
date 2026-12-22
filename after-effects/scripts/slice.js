const fs=require('fs'),cp=require('child_process'),path=require('path');
const out={};
for(const V of ['V1','V2']){const m=JSON.parse(fs.readFileSync(`map_${V}.json`,'utf8'));
 const jobs={};
 for(const fr of m.res){const id=fr.name.split(' · ')[0];fs.mkdirSync(`assets/${id}`,{recursive:true});let i=0;
  for(const L of fr.L){if(!L.p)continue;const [a,x,y,w,h]=L.p;const f=`assets/${id}/${String(i++).padStart(2,'0')}_${L.k}.png`;L.file=f;(jobs[a]=jobs[a]||[]).push([x,y,w,h,f]);}}
 for(const a in jobs){const J=jobs[a];const n=J.length;
  let fc=`[0]split=${n}`+J.map((_,i)=>`[s${i}]`).join('')+';'+J.map(([x,y,w,h],i)=>`[s${i}]crop=${w}:${h}:${x}:${y}[o${i}]`).join(';');
  const args=['-loglevel','error','-y','-i',`matte/${isNaN(a)?a:V+"_"+a}.png`,'-filter_complex',fc];for(let i=0;i<n;i++)args.push('-map',`[o${i}]`,J[i][4]);
  cp.execFileSync('ffmpeg',args);}
 fs.writeFileSync(`map_${V}.json`,JSON.stringify(m));out[V]=Object.values(jobs).reduce((s,j)=>s+j.length,0);}
console.log(out);
