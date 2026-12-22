// Global alignment of VO clauses to pauses (dynamic programming). Writes sentences2.json; compares with sentences.json
const fs=require('fs');const S=require('./sentences.json');
const DUR={V1_P1:208.509,V1_P2:260.5975,V1_P3:203.154,V2_P1:160.993,V2_P2:193.149,V2_P3:232.359};
const A={V1_P1:[['Second, which',52.93]],V1_P2:[["Let's look at the key BIM",84.1],["In Novatr's core curr",240.15]],V1_P3:[["In Novatr's core programme",110.97],["In Novatr's core BIM",180.06]],V2_P1:[['In the previous',7.96],["In this session, we'll",38.6]]};
const spoken=t=>t.replace(/\bBIM\b/g,'bim').replace(/\b([3456])D\b/g,(_,d)=>({3:'three',4:'four',5:'five',6:'six'})[d]+' dee').replace(/\b(ACC|MEP|HVAC|CDE|ISO|BEPs?|BOQs?)\b/g,w=>w.split('').join('ee')+'e').replace(/\d+/g,n=>'x'.repeat(5*n.length)).replace(/[^A-Za-z]/g,'').length;
const out={};
for(const p in S){const P=fs.readFileSync(`novatr/pz_${p}.txt`,'utf8').trim().split('\n').map(l=>l.split(' ').map(Number)).map(([e,d])=>({e,d,s:e-d})).filter(q=>q.e>.3&&q.e<DUR[p]-.3);
 const B=[{e:P.length&&P[0].e<.3?P[0].e:0,s:0,d:0},...P,{e:DUR[p],s:DUR[p]-.1,d:.5}];
 const U=[];S[p].forEach((s,i)=>s.text.split(/(?<=[,:;])\s+/).forEach((c,k)=>U.push({i,k,n:spoken(c),t:c})));U.push({i:S[p].length,k:0,n:0});
 let rate=14,best;for(let it=0;it<5;it++){const n=U.length,m=B.length;const C=[...Array(n)].map(()=>new Float64Array(m).fill(1e9)),K=[...Array(n)].map(()=>Array(m));C[0][0]=0;
  for(let a=0;a<n-1;a++)for(let j=0;j<m-1;j++){if(C[a][j]>1e8)continue;let N=0;for(let b=a+1;b<n;b++){N+=U[b-1].n;const ex=(N+2)/rate+(b-a-1)*.08;const sent=U[b].k===0;
    for(let l=j+1;l<m;l++){const d=B[l].s-B[j].e;if(d>ex*2+1.5)break;let c=((d-ex)/(.12*ex+.22))**2;
     for(let q=j+1;q<l;q++)c+=Math.max(0,B[q].d-.14)*14;                      // unexplained pauses inside a clause
     c+=sent?Math.max(0,.42-B[l].d)*10:Math.abs(B[l].d-.24)*3;if(b===n-1&&l!==m-1)c+=50;
     if(C[a][j]+c<C[b][l]){C[b][l]=C[a][j]+c;K[b][l]=[a,j];}}
    if(sent)break;}}
  let b=n-1,l=m-1,path=[];while(b>0){path.unshift([b,l]);[b,l]=K[b][l];}path.unshift([0,0]);let ch=0,du=0;for(let i=1;i<path.length;i++){for(let a=path[i-1][0];a<path[i][0];a++)ch+=U[a].n;du+=B[path[i][1]].s-B[path[i-1][1]].e;}rate=ch/du;best={path,cost:C[n-1][m-1]/n};}
 out[p]=S[p].map(s=>({...s}));const cl={};for(const [b,l] of best.path){const u=U[b];if(u.i<S[p].length){if(u.k===0)out[p][u.i].t=+B[l].e.toFixed(2);(cl[u.i]=cl[u.i]||[]).push([u.k,+B[l].e.toFixed(2)]);}}
 for(let i=0;i<out[p].length;i++){const s=out[p][i];delete s.dt;s.pause=undefined;
  // clause start times: known pauses, linear by length between them
  const k0=U.findIndex(u=>u.i===i),ks=U.filter(u=>u.i===i),end=out[p][i+1]?B.find(q=>Math.abs(q.e-out[p][i+1].t)<.006).s:DUR[p];const kn=[...cl[i],[ks.length,end]];s.cl=ks.map((u,k)=>{let z=0;while(kn[z+1][0]<=k)z++;const [ka,ta]=kn[z],[kb,tb]=kn[z+1];const sum=(x,y)=>ks.slice(x,y).reduce((q,r)=>q+r.n,0);return +(ta+(tb-ta)*sum(ka,k)/Math.max(1,sum(ka,kb))).toFixed(2);});s.end=+end.toFixed(2);}
 const ch=out[p].map((s,i)=>[s.t,+(s.t-S[p][i].t).toFixed(2),s.text.slice(0,34)]).filter(q=>Math.abs(q[1])>.3);
 console.log(`== ${p} rate ${rate.toFixed(1)} cost ${best.cost.toFixed(2)} moved ${ch.length}/${S[p].length}`);ch.forEach(q=>console.log('  ',...q));
 for(const [st,at] of A[p]||[]){const s=out[p].find(x=>x.text.startsWith(st)),parts=s.text.split(/(?<=[,:;])\s+/);const k=parts.findIndex(c=>/Novatr/.test(c));const e=s.cl[k+1]||s.end;const est=s.cl[k]+(e-s.cl[k])*parts[k].indexOf('Novatr')/parts[k].length;console.log('   ANCHOR',st,'est',est.toFixed(2),'actual',at);}}
fs.writeFileSync('sentences2.json',JSON.stringify(out,null,1));
