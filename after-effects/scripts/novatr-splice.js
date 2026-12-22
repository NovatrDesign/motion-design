// Splice: new "Novatr's" -> original sentence. Same total length, so video sync is unchanged.
const D=require('./novatr-dsp.js'),fs=require('fs'),S=44100;
//            file   N(mid nasal) V(vowel) C(closure) T(tail) E(end)  kind
const occ=[['V1_P1',53.045,53.095,53.335,53.385,53.63,'mid'],['V1_P2',84.155,84.215,84.40,84.45,84.68,'mid'],['V1_P2',240.20,240.27,240.475,240.545,240.77,'start'],
 ['V1_P3',111.03,111.10,111.30,111.365,111.585,'start'],['V1_P3',180.11,180.185,180.45,180.515,180.735,'start'],['V2_P1',7.985,8.06,8.26,8.31,8.58,'mid'],['V2_P1',38.60,38.685,38.875,38.94,39.18,'mid']];
const nx=D.rd('new_novatrs.wav'),nl=[.09,.157,.475,.555,.93];
const contour=(x,a,b)=>{const p=D.f0(x,(a-.05)*S|0,(b+.05)*S|0).filter(q=>q[1]>120&&q[1]<450).map(q=>[q[0]+.02,q[1]]);return t=>{if(t<=p[0][0])return p[0][1];for(let i=1;i<p.length;i++)if(t<=p[i][0]){const u=(t-p[i-1][0])/(p[i][0]-p[i-1][0]);return p[i-1][1]*(1-u)+p[i][1]*u;}return p[p.length-1][1];};};
const nf=contour(nx,.04,.80);const voiced=t=>(t>.045&&t<.485)||(t>.555&&t<.775);
// pitch marks on the new word
const marks=[];for(let t=.03;t<1.0;){if(!voiced(t)){marks.push([t*S|0,220]);t+=.005;continue;}const per=S/nf(t);const c=t*S|0;let b=c,bv=-9;for(let i=c-per*.25|0;i<c+per*.25;i++)if(nx[i]>bv){bv=nx[i];b=i;}marks.push([b,per]);t=(b+per)/S;}
const db=x=>10**(x/20);const seg=(x,a,b)=>D.rms(x,a*S|0,b*S|0);
const wav=(f,x)=>{const b=Buffer.alloc(44+x.length*2);b.write('RIFF',0);b.writeUInt32LE(36+x.length*2,4);b.write('WAVEfmt ',8);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(1,22);b.writeUInt32LE(S,24);b.writeUInt32LE(S*2,28);b.writeUInt16LE(2,32);b.writeUInt16LE(16,34);b.write('data',36);b.writeUInt32LE(x.length*2,40);x.forEach((v,i)=>b.writeInt16LE(Math.max(-32768,Math.min(32767,Math.round(v*32767))),44+i*2));fs.writeFileSync(f,b);};
const W={},Z={};occ.forEach(([f,N,V,C,T,E,kind],k)=>{const x=W[f]||(W[f]=D.rd(f+'.wav'));const z=Z[f]||(Z[f]=Float32Array.from(x));const of=contour(x,N,E);
 const ex=.03,tl=[N,V,C+ex,T+ex,E+ex];                    // 30 ms longer, taken from the silent gap before "core"
 const orig=t=>t<V?t:t<C+ex?V+(t-V)*(C-V)/(C+ex-V):t-ex;  // where to read the original melody
 const map=t=>{let i=0;while(i<3&&t>tl[i+1])i++;return nl[i]+(t-tl[i])/(tl[i+1]-tl[i])*(nl[i+1]-nl[i]);};
 const a=(N-.02)*S|0,b=(E+ex)*S|0,o=new Float64Array(b-a),w=new Float64Array(b-a);let mi=0,rmax=0,rmid=[],rt=[];
 for(let p=a;p<b;){const t=p/S,s=map(t)*S;mi=0;for(let i=1;i<marks.length;i++)if(Math.abs(marks[i][0]-s)<Math.abs(marks[mi][0]-s))mi=i;const [c,per]=marks[mi];const v=voiced(c/S);const tp=v?S/of(orig(t)):per;if(v)(c/S>.5?rt:rmid).push(per/tp);
  const h=Math.round(per);for(let i=-h;i<=h;i++){const q=Math.round(p)+i-a;if(q<0||q>=o.length||c+i<0||c+i>=nx.length)continue;const g=.5+.5*Math.cos(Math.PI*i/h);o[q]+=nx[c+i]*g;w[q]+=g;}p+=tp;}
 for(let i=0;i<o.length;i++)o[i]/=Math.max(w[i],.5);
 const at=t=>Math.round((t*S-a));const r=(p,q)=>D.rms(o,at(p),at(q));
 const g=[seg(x,N-.02,V)-r(N-.02,V),seg(x,V,C)-r(V,C+ex),Math.min(14,seg(x,T,E-.07)-2-r(T+ex,E+ex-.07))];
 const gt=t=>{const pts=[[N,g[0]],[V,g[0]],[V+.02,g[1]],[C+ex,g[1]],[T+ex,g[2]],[E+ex,g[2]]];if(t<=pts[0][0])return g[0];for(let i=1;i<6;i++)if(t<=pts[i][0]){const u=(t-pts[i-1][0])/(pts[i][0]-pts[i-1][0]);return pts[i-1][1]*(1-u)+pts[i][1]*u;}return g[2];};
 const y=Float32Array.from(x.slice((N-3)*S|0,(E+3)*S|0)),off=(N-3)*S|0,xf=.02*S;
 for(let i=0;i<o.length;i++){const u=Math.min(1,i/xf),e=Math.min(1,(o.length-i)/(xf));const m=Math.min(u,e);const q=a+i-off;z[a+i]=z[a+i]*(1-m)+o[i]*db(gt((a+i)/S))*m;y[q]=y[q]*(1-m)+o[i]*db(gt((a+i)/S))*m;}
 const nm=`test_${k+1}_${f}_${kind}`;wav(nm+'_after.wav',y);wav(nm+'_before.wav',x.slice((N-3)*S|0,(E+3)*S|0));
 const av=z=>z.reduce((p,q)=>p+q,0)/z.length;const L=(p)=>p.toFixed(2);
 // join check: level and pitch either side of the entry join
 const chk=D.f0(y,(3-.06)*S|0,(3+.09)*S|0).filter(q=>q[1]);
 console.log(k+1,f,N.toFixed(2),kind,'| speed: vowel x'+L((nl[2]-nl[1])/(C+ex-V)),'tail x'+L((nl[4]-nl[3])/(E-T)),'| pitch: start x'+L(av(rmid)),'end x'+L(av(rt)),'max x'+L(Math.max(...rt)),'| gain',g.map(z=>z.toFixed(0)).join('/'),'| join pitch',chk.map(q=>q[1]|0).join(' '));});

const OUT='D:/AEC-Video/VO final/';for(const f in Z){const v=f[1],p=f[4];wav(OUT+'vid'+v+'/vid'+v+'_part'+p+' (novatr fixed).wav',Z[f]);console.log('wrote',f,Z[f].length/S);}
