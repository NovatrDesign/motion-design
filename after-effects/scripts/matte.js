const cp=require('child_process'),fs=require('fs');
const PAT=new RegExp(process.argv[2]||"^[VR]\\d_\\d\\.png$"); // optional sheet filter
const N=4000*4000;
for(const f of fs.readdirSync('atlas').filter(f=>PAT.test(f))){
 const rd=p=>cp.execFileSync('ffmpeg',['-loglevel','error','-i',p,'-f','rawvideo','-pix_fmt','rgba','-'],{maxBuffer:1<<27});
 const D=rd('atlas/'+f),W=rd('atlas/W_'+f),O=Buffer.alloc(N*4);
 for(let i=0;i<N*4;i+=4){
  const d=(W[i]-D[i])+(W[i+1]-D[i+1])+(W[i+2]-D[i+2]);
  let a=1-d/675; if(a<=0.002){continue;} if(a>1)a=1;
  for(let c=0;c<3;c++){let v=(D[i+c]-30*(1-a))/a;O[i+c]=v<0?0:v>255?255:Math.round(v);}
  O[i+3]=Math.round(a*255);}
 cp.execFileSync('ffmpeg',['-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','4000x4000','-i','-','matte/'+f],{input:O,maxBuffer:1<<27});
 console.log(f);}
