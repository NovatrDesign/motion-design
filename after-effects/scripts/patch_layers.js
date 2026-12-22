// Swap re-exported unit layers into map_V1/V2.json. Usage: node patch_layers.js layers_R6.json R6
const fs=require('fs');const [,,file,tag]=process.argv;const N=JSON.parse(fs.readFileSync(file,'utf8'));let n=0;
for(const V of ['V1','V2']){const m=JSON.parse(fs.readFileSync(`map_${V}.json`,'utf8'));
 for(const r of N.res){if(!r.f.startsWith(V))continue;const fr=m.res.find(x=>x.name.startsWith(r.f));
  const U=fr.L.filter(l=>l.k==='unit');if(U.length!==r.L.length)throw new Error(r.f+' count '+U.length+' vs '+r.L.length);
  r.L.forEach((l,i)=>{if(l.n!==U[i].n)throw new Error(r.f+' '+l.n+' vs '+U[i].n);U[i].p=[`${tag}_${l.p[0]}`,...l.p.slice(1)];n++;});}
 fs.writeFileSync(`map_${V}.json`,JSON.stringify(m));}
console.log('patched',n);
