#!/usr/bin/env python3
"""mklive.py <built page's folder> <2d folder of that commit> <out>: the version people play, for the GitHub page (decision 160)

https://rockerjaxrules.github.io/Hollow-acre/ serves this branch as it stands. The version people play is a folder of its own, hollow-acre/2d/live/. It
changes only when a version has passed every check and is put there on purpose; what is still being worked on never shows in it. An open page asks
version.json every few minutes (src/update.js) and goes over to the newer one by itself.
 - index.html: the built page, with both rebuild switches on; the pictures it names come in the image packs, as on the private test page
 - spr/: the pictures it asks for by name while it runs, as they were in that commit (the same files as in hollow-acre/2d/spr, so git keeps them once)
 - sw.js (live_sw.js), version.json, manifest: its own
 - files.json: every file and what is in it. The page keeps the whole game on the device with it (live_keep.js), so that it plays without a connection: the owner,
   "Important it works offline still" (decision 199). The title says when all of it is there. test_offline.js opens it with the server gone
It lies inside hollow-acre/2d/ because the apps on people's home screens and the desktop app start there: hollow-acre/2d/index.html, the old game, sends
them on to live/ (its first script). With ?old=1, in a frame (the demo), in an app that has never been online or anywhere but on github.io the old game stays.
Both games live on one address, and a browser gives one address one drawer for saves. So the new one puts a word in front of everything it keeps: neither
can read, change or clear what the other has. Whoever has a farm in the old game finds a line on the new title that leads to it."""
import sys,os,re,json,shutil,hashlib
B,T,O=sys.argv[1:4]
KEEP='''(function(){var P='new:',S=Storage.prototype,g=S.getItem,s=S.setItem,r=S.removeItem,k=S.key,n=Object.getOwnPropertyDescriptor(S,'length').get;
S.getItem=function(a){return g.call(this,P+a);};S.setItem=function(a,v){s.call(this,P+a,v);};S.removeItem=function(a){r.call(this,P+a);};
S.clear=function(){for(var i=n.call(this)-1;i>=0;i--){var a=k.call(this,i);if(a&&a.indexOf(P)===0)r.call(this,a);}};
if(window.IDBFactory){var I=IDBFactory.prototype,o=I.open,d=I.deleteDatabase;I.open=function(a,v){return v===undefined?o.call(this,P+a):o.call(this,P+a,v);};I.deleteDatabase=function(a){return d.call(this,P+a);};}
addEventListener('storage',function(e){if(!e.isTrusted)return;e.stopImmediatePropagation();if(e.key&&e.key.indexOf(P)===0)dispatchEvent(new StorageEvent('storage',{key:e.key.slice(P.length),oldValue:e.oldValue,newValue:e.newValue,url:e.url,storageArea:e.storageArea}));},true);
// the page's server turns a file away now and then (503); the game takes a picture that didn't come for one that isn't there. So what fails is asked for again, up to four times
var IP=HTMLImageElement.prototype,D=Object.getOwnPropertyDescriptor(IP,'src'),W=[300,900,2500,6000],F=window.fetch,own=function(u){return /[?&]b=\\d/.test(u)&&!/^(data|blob):/.test(u);};
Object.defineProperty(IP,'src',{configurable:true,enumerable:true,get:function(){return D.get.call(this);},set:function(v){var im=this,u=String(v),c=0;if(im.__again){im.removeEventListener('error',im.__again,true);im.__again=null;}
if(own(u)){im.__again=function(e){if(c>=W.length)return;e.stopImmediatePropagation();var h=im.__again;setTimeout(function(){if(im.__again===h)D.set.call(im,u+'&again='+c);},W[c++]);};im.addEventListener('error',im.__again,true);}D.set.call(im,v);}});
window.fetch=function(u,o){var me=this,A=arguments,s=typeof u==='string'?u:'';if(!own(s))return F.apply(me,A);var c=0;return (function go(){return F.apply(me,A).then(function(r){if(r.status<500||c>=W.length)return r;return new Promise(function(z){setTimeout(z,W[c++]);}).then(go);},function(e){if(c>=W.length||navigator.onLine===false)throw e;return new Promise(function(z){setTimeout(z,W[c++]);}).then(go);});})();};
addEventListener('DOMContentLoaded',function(){var L=localStorage,t=document.getElementById('title'),i,a,on=false;for(i=n.call(L)-1;i>=0;i--){a=k.call(L,i);if(a&&/^hollowSave1/.test(a)&&!/_|v3$/.test(a))on=true;}
if(!on||!t)return;a=document.createElement('a');a.id='oldFarm';a.href='../?old=1';a.textContent='Your farm in the old game is still there';a.style.cssText='position:absolute;left:0;right:0;bottom:calc(env(safe-area-inset-bottom,0px) + 30px);margin:auto;width:max-content;max-width:90%;color:#e8c88a;font-size:14px;text-decoration:underline;z-index:3';t.appendChild(a);
// (on a low screen the middle is full down to the edge: there it stands in the corner, left of 'How to play')
a=document.createElement('style');a.textContent='@media (max-height:470px){#oldFarm{left:12px!important;right:auto!important;bottom:0!important;max-width:calc(50vw - 64px)!important;padding:10px 0}}';document.head.appendChild(a);});})();'''
s=open(B+'/hollow-acre-2d.html').read()
assert 'window.HOLLOW_V3=1' in s and "SH.on=q.get('sh')!=='0'" in s,'the built page has no rebuild switches in it (mkplay.sh)'
i=s.index('<script');s=s[:i]+'<script>'+KEEP+'</script>'+s[i:]
b=re.search(r'BUILD_ID="(\d+)"',s).group(1)
H=os.path.dirname(os.path.abspath(__file__));CSS="#offKeep{position:absolute;left:calc(env(safe-area-inset-left,0px) + 14px);top:calc(env(safe-area-inset-top,0px) + 50px);font:16px/16px 'Acre Text',Georgia,serif;color:#e8d8b4;text-shadow:1px 0 #1c120c,-1px 0 #1c120c,0 1px #1c120c,0 -1px #1c120c;pointer-events:none;z-index:3}#offKeep.ok{color:#c4d694}@media (max-width:500px){#offKeep{top:calc(env(safe-area-inset-top,0px) + 62px)}}"
k=open(H+'/live_keep.js').read().replace('@@BUILD@@',b).replace('@@CSS@@',json.dumps(CSS));i=s.index('</script>',s.index('<script>'+KEEP))+9;s=s[:i]+'<script>'+k+'</script>'+s[i:]
shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
open(O+'/index.html','w').write(s)
json.dump({'id':b},open(O+'/version.json','w'))
L=json.load(open(B+'/packs.json'));assert L['id']==b,('the packs are of another build',L['id'],b)
for f in ['packs.json']+L['packs']+['icon-192.png','icon-512.png']:shutil.copyfile(B+'/'+f,O+'/'+f)
shutil.copyfile(B+'/manifest.webmanifest',O+'/manifest.webmanifest')
shutil.copyfile(H+'/live_sw.js',O+'/sw.js')
for d in ('sh','v3','lpc/n9icons','lpc/obj/n9t'):shutil.copytree(T+'/spr/'+d,O+'/spr/'+d)
shutil.copytree(B+'/vendor',O+'/vendor')
L={}
for r,_,fs in os.walk(O):
    for f in fs:
        p=os.path.relpath(os.path.join(r,f),O).replace(os.sep,'/')
        if p not in('index.html','version.json','sw.js','manifest.webmanifest'):L[p]=hashlib.sha1(open(O+'/'+p,'rb').read()).hexdigest()[:12]
json.dump({'id':b,'files':dict(sorted(L.items()))},open(O+'/files.json','w'),separators=(',',':'))
n=sum(len(f) for _,_,f in os.walk(O));z=sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(O) for f in fs)
print('live',b,n,'files',round(z/1e6,1),'MB')
