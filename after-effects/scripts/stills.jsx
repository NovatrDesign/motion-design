(function(){var R="D:/AEC-Video/AfterFX/build/";var LOG=new File(R+"stills_log.txt");LOG.open("w");
try{var f=new File(R+"shots.json");f.open("r");var S=eval(f.read());f.close();
var comps={};for(var i=1;i<=app.project.numItems;i++){var it=app.project.item(i);if(it instanceof CompItem&&/ · Main$/.test(it.name))comps[it.name.indexOf("Video 1")===0?"V1":"V2"]=it;}
for(var j=0;j<S.length;j++){var c=comps[S[j][0]];var out=new File(R+"preview/"+S[j][1]+".png");c.saveFrameToPng(S[j][2],out);LOG.writeln("ok "+S[j][1]);}
}catch(e){LOG.writeln("ERROR "+e.line+" "+e.toString());}LOG.close();})();
