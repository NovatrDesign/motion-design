const fs=require('fs'),cp=require('child_process');
const d=JSON.parse(fs.readFileSync('data.jsx','utf8').replace('var DATA=','').replace(/;\s*$/,''));
const res={};
for(const V in d){const fr=d[V].frames;fr.forEach((f,i)=>{const D=(fr[i+1]?fr[i+1].t:(d[V].voDur.reduce((a,b)=>a+b)))-f.t+0.5;
 for(const l of f.L)if(l.k==='video'){const win=l.out-l.in;if(win/D>=0.85)continue;
  const a=Math.max(0,l.in-30),b=l.out+45;
  const o=cp.spawnSync('ffmpeg',['-hide_banner','-ss',''+a,'-i',l.file,'-t',''+(b-a),'-an','-vf',"scale=320:-1,select='gt(scene,0.35)',showinfo",'-f','null','-'],{encoding:'utf8'}).stderr;
  const cuts=[...o.matchAll(/pts_time:([\d.]+)/g)].map(m=>+(+m[1]+a).toFixed(2));
  const dur=+cp.execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',l.file]).toString();
  res[f.id+'|'+l.key]={in:l.in,out:l.out,D:+D.toFixed(2),dur,cuts};}})}
fs.writeFileSync('cuts.json',JSON.stringify(res,null,0));for(const k in res)console.log(k,JSON.stringify(res[k]));
