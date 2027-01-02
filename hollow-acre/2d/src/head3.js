/* What is worn on the head, on the new figures (decision 219): hats, glasses, scarf, hoops, bow and eyepatch, hers and his (sheets by
   tools/art2x/reset/head_lay.py). src/sh1.js composes a look layer by layer; two kinds of layer need more than being laid on:
   - a hat's sheet holds two marks that are never drawn: #ff00ff, the hair and the beard it cuts away (wdComposeRows reads that one itself), and
     its "brim" colour, the shade under its brim: the skin or the hair there goes one step down its own ramp, as this look draws it, never into
     a deep step;
   - the eyepatch's strap goes round the head and is drawn once, for her bob: over a shorter cut it is kept only where there is head under it.
   Both are composed in passes: the layers under the piece, the piece alone, then what lies over it. */
if(V3.on&&typeof SH!=='undefined'&&SH.on&&SH.base&&SH.base.wdComposeRows){
  const HD3={base:SH.base.wdComposeRows};
  const SH_ATOP=new Set(['pl_glasses_eyepatch']);
  const shBrim=(w,L,n)=>{const m=new Map();for(let i=0;i<n;i++){const l=L[i],s=l.sh;if(!s||l.kind!=='base'&&l.kind!=='hair'&&l.kind!=='beard')continue;const M=shMaps(w,l).M,as=h=>{const c=hexRGB(h);return M.get(wdKey(c))||c;};
      for(const k in s.keys){const K=s.keys[k];if(K.kind!=='skin'&&K.kind!=='hair')continue;const st={};for(const [h,v] of K.steps)st[v]=as(h);
        for(const v of K.kind==='skin'?[4,3]:[5,4,3])if(st[v]&&st[v-1])m.set(wdKey(st[v]),st[v-1]);
        if(K.kind==='skin')for(const d of s.derive||[])if(d[1]===k&&d[2]===3&&st[2])m.set(wdKey(as(d[0])),st[2]);}}return m;};
  const shRows=function(w,tool,r0,r1,out,fo,o){const B=HD3.base,L=wdLayers(w,tool),sp=[];
    L.forEach((l,i)=>{if(!l.sh||!l.e)return;if(SH_ATOP.has(l.e.layer)&&!l.name.includes('_uh_'))sp.push([i,'on']);else if(l.kind==='hat'&&l.sh.brim)sp.push([i,'hat']);});
    if(!sp.length||(o&&o.lay))return B.apply(this,arguments);o=o||{};const W=o.w||432,X0=o.x0||0;let from=0;
    for(const [ai,kind] of sp){const f0=from;B(w,tool,r0,r1,out,fo,Object.assign({},o,{lay:(l,li)=>li>=f0&&li<ai}));from=ai+1;
      const t=new Uint8ClampedArray(out.length);B(w,tool,r0,r1,t,null,Object.assign({},o,{lay:(l,li)=>li===ai,noFace:true}));
      if(kind==='on'){const keep=[];for(let i=0,p=0;i<t.length;i+=4,p++){if(!t[i+3])continue;const fx=(X0+p%W)%WD_FW,fy=((p/W)|0)%WD_FH;
          if(fx>0&&fx<WD_FW-1&&fy>0&&fy<WD_FH-1&&out[i+3]&&out[i-1]&&out[i+7]&&out[i+3-W*4]&&out[i+3+W*4])keep.push(i);}
        for(const i of keep){out[i]=t[i];out[i+1]=t[i+1];out[i+2]=t[i+2];out[i+3]=255;}continue;}
      const mk=wdKey(hexRGB(L[ai].sh.brim)),dn=shBrim(w,L,ai);for(let i=0;i<t.length;i+=4){if(!t[i+3])continue;const q=(t[i]<<16)|(t[i+1]<<8)|t[i+2];
        if(q!==mk){out[i]=t[i];out[i+1]=t[i+1];out[i+2]=t[i+2];out[i+3]=255;continue;}
        const c=out[i+3]&&dn.get((out[i]<<16)|(out[i+1]<<8)|out[i+2]);if(c){out[i]=c[0];out[i+1]=c[1];out[i+2]=c[2];}}}
    return B(w,tool,r0,r1,out,fo,Object.assign({},o,{lay:(l,li)=>li>=from}));};
  SH.base.wdComposeRows=function(){return (SH.cur?shRows:HD3.base).apply(this,arguments);};
}
v3Part('head3');
