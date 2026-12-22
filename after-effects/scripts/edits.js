// Clean edits: joins caption-free stretches of a source clip into one file. [start, end, crop?]
const cp=require('child_process'),fs=require('fs');const S='D:/AEC-Video/softwares yt downloads/',O=S+'_ae/';
const FC='1344:756:536:12',EC='1618:910:302:0';
const E={
 'V2_09 Civil 3D (clean edit v2)':['V2_06 Civil 3D.mp4','1280:720',[[97.1,100.7],[45.47,48.05],[28.6,30.78],[48.17,49.8],[43.25,45.35],[141.65,145.6],[105.6,107]]],
 'V2_22 Enscape (clean edit v2)':['V2_17 Enscape.mp4','1920:1080',[[2.95,4.4],[5.3,7.4],[12.6,15.9,EC],[16.68,18.5],[25.05,28.1],[37.5,41.3],[63.1,65.2]]],
 'V2_23 AgaCAD (clean edit v2)':['V2_18 AgaCAD.mp4','1920:1080',[[76.6,81.8],[91.5,94.8],[107.6,114.5]]],
 'V2_25 Forma analysis (clean edit v2)':['V2_20 Forma.mp4','1920:1080',[[28,32.35],[49.75,64.35,FC]]],
 'V2_26 Forma massing (clean edit v2)':['V2_20 Forma.mp4','1920:1080',[[36,37.4,FC],[37.48,40.6,FC],[40.75,42.65],[84.45,91.1]]]};
// each edit is slowed slightly to outlast its frame (layer length + 0.4 s), so it never freezes
const LEN={'V2_09':19.62,'V2_22':20.16,'V2_23':15.64,'V2_25':19.51,'V2_26':13.48};
const P=Object.entries(E).map(([n,[src,size,seg]])=>new Promise((ok,no)=>{
 const T=seg.reduce((q,s)=>q+s[1]-s[0],0),sp=Math.max(1,(LEN[n.slice(0,5)]+0.4)/T).toFixed(5);const a=['-loglevel','error','-y'];seg.forEach(s=>a.push('-ss',''+s[0],'-t',''+(s[1]-s[0]).toFixed(3),'-i',S+src));
 const f=seg.map((s,i)=>`[${i}:v]${s[2]?'crop='+s[2]+',':''}scale=${size}:flags=lanczos,setsar=1,setpts=(PTS-STARTPTS)*${sp},fps=30[v${i}]`).join(';')+';'+seg.map((s,i)=>`[v${i}]`).join('')+`concat=n=${seg.length}:v=1[v]`;
 a.push('-filter_complex',f,'-map','[v]','-an','-c:v','libx264','-crf','13','-preset','medium','-pix_fmt','yuv420p',O+n+'.mp4');
 cp.execFile('ffmpeg',a,(e,o,er)=>{if(e)return no(new Error(n+er));const d=+cp.execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',O+n+'.mp4']);console.log(n,d);ok([n,d]);});}));
Promise.all(P).then(r=>{const D=Object.fromEntries(r),x=require('./ext.json'),c=require('./crops.json');
 const K={'V2_09|V2-04_civil3d_corridor-plan':0,'V2_22|V2-10_enscape_revit-live':1,'V2_23|V2-10_agacad_door-marks':2,'V2_25|V2-11_forma_analysis':3,'V2_26|V2-11_forma_massing-to-revit':4},N=Object.keys(E);
 for(const k in K){const n=N[K[k]];x[k]={in:0,out:LEN[n.slice(0,5)],loop:false,file:O+n+'.mp4'};}
 c['V2_20|V2-09_claude-revit_prompt-model']=[130,0,1654,930];
 fs.writeFileSync('ext.json',JSON.stringify(x,null,1));fs.writeFileSync('crops.json',JSON.stringify(c,null,1));});
