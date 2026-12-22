const S=require('D:/AEC-Video/work/sentences.json');const off={V1_P1:0,V1_P2:208.509375,V1_P3:208.509375+260.5975,V2_P1:0,V2_P2:160.992625,V2_P3:160.992625+193.149375};
const all={V1:[],V2:[]};for(const p in S)for(const s of S[p])all[p.slice(0,2)].push({t:off[p]+s.t,text:s.text});
for(const V in all)all[V].sort((a,b)=>a.t-b.t);
// time a keyword is spoken: sentence start + char share of (next start - start - 0.35)
function kw(V,word,after){const L=all[V];for(let i=0;i<L.length;i++){const s=L[i];if(after&&s.t<after-0.01)continue;const p=s.text.indexOf(word);if(p<0)continue;
 const dur=(L[i+1]?L[i+1].t:s.t+s.text.length/15)-s.t-0.35;return +(s.t+dur*p/s.text.length).toFixed(2);}throw new Error('nf '+V+' '+word);}
const C={
 V1_04:['First, what','Second, which','And third'],
 V1_09:['SketchUp model is mostly','that a BIM model'],
 V1_14:['email and WhatsApp','Google Drive and Dropbox','MS Project and Excel','manual drawing overlays'],
 V1_17:['In AutoCAD, if you select','In a BIM tool'],
 V1_19:['With traditional drawings','With a BIM model, they click'],
 V1_24:['Cutting a new section','In Revit, it takes about'],
 V1_32:['Lumion or V-Ray','Twinmotion lets'],
 V1_33:['EF-Tools is','Model Checker checks','Glyph AI is','Plannerly is','And Trimble Connect'],
 V1_34:['drafts in AutoCAD','models in SketchUp','renders in Lumion','shares drawings over','Then the coordination team'],
 V1_35:['built in Revit','coordinated in Navisworks','ACC keeps','Schedules and quantities come','Twinmotion handles'],
 V1_38:['In Phase 1','In Phase 2','In Phase 3','In Phase 4','And in Phase 5'],
 V1_39:['AutoCAD is traditionally','On the BIM side'],
 V2_03:['advanced software in','where each tool','which domain'],
 V2_13:['ten thousand bags','the five hundred'],
 V2_18:['numbering every door','With a single Dynamo'],
 V2_29:['Architecture professionals','Civil and Structural professionals','MEP professionals continue'],
 V2_30:['3D is the model','4D adds time','5D adds cost','6D adds asset'],
 V2_31:['The core curriculum','The advanced pathways','toward focused roles'],
};
const F=require('D:/AEC-Video/work/frames.json');const out={};
for(const id in C){const V=id.slice(0,2);const f=F.find(x=>x.name.startsWith(id));out[id]=C[id].map(w=>kw(V,w,f.t-0.5));console.log(id,f.t,out[id].join(' '));}
require('fs').writeFileSync('cues.json',JSON.stringify(out));
