// Time Warp VII live QC walk. Paste into the route page's console (or run via the browser pane's javascript tool).
// Renders every slide, checks photo/text/buttons, and reports; also shuffles each decision 20x. Never posts: stubs sendBeacon first.
(function(){
  const real=navigator.sendBeacon; let beacons=0; navigator.sendBeacon=function(){ beacons++; return true; };
  const out={route:ROUTE.id, slides:SLIDES.length, missingPhoto:[], noText:[], noButtons:[], badTarget:[], shuffle:{}, beacons:0};
  const ids=new Set(SLIDES.map(s=>s.id));
  SLIDES.forEach(s=>{
    if(s.type!=='gameover'){ const pf=s.photo||(s.scene&&SCENES[s.scene]); if(!pf) out.missingPhoto.push(s.id); }
    if(s.type!=='review' && !(s.lines&&s.lines.length)) out.noText.push(s.id);
    if(!(s.buttons&&s.buttons.length)) out.noButtons.push(s.id);
    (s.buttons||[]).forEach(b=>{ if(!['HOME','BACK'].includes(b.target)&&!ids.has(b.target)) out.badTarget.push(s.id+'->'+b.target); });
  });
  // shuffle check: where does the good button land over 20 renders
  const saveSent=sent; sent=true;
  SLIDES.filter(s=>s.type==='decision').forEach(d=>{
    const goods=d.buttons.map((b,i)=>b.good?i:-1).filter(i=>i>=0); const pos={};
    for(let k=0;k<20;k++){ render(d.id); const bs=[...document.querySelectorAll('.slide.active .btn, .slide:last-child .btn')]; const idx=bs.findIndex(b=>goods.includes(parseInt(b.dataset.i))); pos[idx]=(pos[idx]||0)+1; }
    out.shuffle[d.id]={good:goods.length, positions:pos};
  });
  render(SLIDES[0].id); sent=saveSent; out.beacons=beacons; navigator.sendBeacon=real;
  return out;
})();
