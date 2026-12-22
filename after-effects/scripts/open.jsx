(function(){var L=new File("D:/AEC-Video/AfterFX/build/open_log.txt");L.open("w");
try{var f=new File("D:/AEC-Video/AfterFX/sales training vid_v2.aep");
if(!app.project||!app.project.file||app.project.file.fsName!==f.fsName){ if(app.project) app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES); app.open(f);}
var n=0,m=null;for(var i=1;i<=app.project.numItems;i++){var it=app.project.item(i);if(it instanceof CompItem){n++;if(it.name==="Video 1 · Main")m=it;}}
L.writeln("comps "+n+" main "+(m?m.duration:"none"));
if(m){m.openInViewer();m.time=4;}
}catch(e){L.writeln("ERROR "+e.toString());}L.close();})();
