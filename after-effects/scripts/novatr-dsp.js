const fs=require('fs');
exports.rd=f=>{const b=fs.readFileSync(f);let p=12;while(b.toString('latin1',p,p+4)!=='data')p+=8+b.readUInt32LE(p+4);const n=Math.min(b.readUInt32LE(p+4),b.length-p-8)>>1;const o=new Float32Array(n);for(let i=0;i<n;i++)o[i]=b.readInt16LE(p+8+2*i)/32768;return o;};
const N=1024,H=441,SR=44100;exports.H=H;
function fft(re,im){const n=re.length;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]];}}
 for(let l=2;l<=n;l<<=1){const a=-2*Math.PI/l;for(let i=0;i<n;i+=l)for(let k=0;k<l/2;k++){const c=Math.cos(a*k),s=Math.sin(a*k),u=i+k,v=u+l/2;const x=re[v]*c-im[v]*s,y=re[v]*s+im[v]*c;re[v]=re[u]-x;im[v]=im[u]-y;re[u]+=x;im[u]+=y;}}}
const mel=f=>2595*Math.log10(1+f/700),im_=m=>700*(10**(m/2595)-1);const M=26;const pts=[...Array(M+2)].map((_,i)=>im_(mel(80)+(mel(8000)-mel(80))*i/(M+1))*N/SR);
exports.mfcc=x=>{const F=[];for(let s=0;s+N<=x.length;s+=H){const re=new Float64Array(N),im=new Float64Array(N);for(let i=0;i<N;i++)re[i]=(x[s+i]-(i?0.97*x[s+i-1]:0))*(0.5-0.5*Math.cos(2*Math.PI*i/(N-1)));fft(re,im);
 const e=[];for(let m=0;m<M;m++){let q=1e-9;for(let k=Math.ceil(pts[m]);k<pts[m+2];k++){const w=k<pts[m+1]?(k-pts[m])/(pts[m+1]-pts[m]):(pts[m+2]-k)/(pts[m+2]-pts[m+1]);q+=w*(re[k]**2+im[k]**2);}e.push(Math.log(q));}
 const c=[];for(let k=1;k<=13;k++){let q=0;for(let m=0;m<M;m++)q+=e[m]*Math.cos(Math.PI*k*(m+.5)/M);c.push(q*Math.sqrt(2/M));}F.push(c);}return F;};
exports.rms=(x,a,b)=>{let q=0;for(let i=a;i<b;i++)q+=x[i]*x[i];return 10*Math.log10(q/(b-a)+1e-12);};
// pitch by normalised autocorrelation, 40 ms windows
exports.f0=(x,a,b)=>{const o=[];for(let s=a;s+2646<b;s+=441){if(exports.rms(x,s,s+1764)<-38){o.push([s/SR,0]);continue;}let best=0,bl=0;for(let l=110;l<700;l++){let c=0,e1=0,e2=0;for(let i=0;i<1764;i+=2){const u=x[s+i],v=x[s+i+l]||0;c+=u*v;e1+=u*u;e2+=v*v;}c/=Math.sqrt(e1*e2)+1e-9;if(c>best+0.02){best=c;bl=l;}}o.push([s/SR,best>0.7?SR/bl:0]);}return o;};
