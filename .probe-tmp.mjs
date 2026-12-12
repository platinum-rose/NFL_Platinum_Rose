import { chromium } from 'playwright';
const b = await chromium.launch();
const p = await b.newPage();
const errs=[]; p.on('pageerror', e=>errs.push(String(e).slice(0,200))); p.on('console', m=>{ if(m.type()==='error') errs.push('console: '+m.text().slice(0,200)); });
await p.goto('file://' + process.cwd() + '/public/live-tracker-sunday.html');
await p.waitForTimeout(20000);
const r = await p.evaluate(() => {
  const out=[];
  document.querySelectorAll('.leg-item[data-player]').forEach(el=>{
    const pl=el.getAttribute('data-player'); if(!/Daniels|Burrow/.test(pl)) return;
    const k=el.getAttribute('data-key'); const cs=document.getElementById('card-stat-'+k);
    out.push(pl+' | '+el.getAttribute('data-market')+' | '+(cs?cs.textContent:'NO card-stat'));
  });
  const m = window.athleteLiveStatsMap || (typeof athleteLiveStatsMap!=='undefined'? athleteLiveStatsMap:null);
  return {out, daniels: m ? JSON.stringify(m['jayden daniels']||null).slice(0,200) : 'map not global'};
});
console.log(JSON.stringify(r,null,1)); console.log(errs.slice(0,8).join('\n'));
await b.close();
