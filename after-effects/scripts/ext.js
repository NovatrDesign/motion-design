const fs=require('fs');const C=JSON.parse(fs.readFileSync('cuts.json','utf8'));const out={};
for(const k in C){const c=C[k];const T=+(c.D*0.85).toFixed(2);const montage=c.cuts.filter(t=>t>c.in-30&&t<c.out+45).length/75>0.1;
 let a=c.in,b=c.out;const need=()=>T-(b-a);
 const nextCut=montage?1e9:Math.min(...c.cuts.filter(t=>t>c.out+0.2),1e9);
 b=Math.min(c.dur-0.5,nextCut-0.15,a+T);
 if(need()>0){const prevCut=montage?0:Math.max(...c.cuts.filter(t=>t<c.in-0.2),0);a=Math.max(prevCut+0.15,b-T,0);}
 out[k]={in:+a.toFixed(2),out:+b.toFixed(2),T,loop:need()>0.3,montage};
 console.log(k.padEnd(48),c.in+'-'+c.out,'->',out[k].in+'-'+out[k].out,'T',T,montage?'montage':'',out[k].loop?'LOOP':'');}
fs.writeFileSync('ext.json',JSON.stringify(out));
