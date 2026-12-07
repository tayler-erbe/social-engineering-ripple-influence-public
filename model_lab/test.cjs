const puppeteer=require('C:/dev/skyrule-app/node_modules/puppeteer-core');
const fs=require('fs'),path=require('path');
const src=fs.readFileSync(path.join(__dirname,'model_lab.html'),'utf8');
const wrapped='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{color-scheme:light}body{margin:0}[hidden]{display:none!important}</style></head><body>'+src+'</body></html>';
fs.writeFileSync(path.join(__dirname,'wrapped.html'),wrapped);
const url=require('url').pathToFileURL(path.join(__dirname,'wrapped.html')).href;
(async()=>{
 const b=await puppeteer.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:'new',args:['--allow-file-access-from-files']});
 const ids=['overview','ising','kuramoto','skyrule-network','differential','diathesis','trait-activation','uplift','matched-messaging','nudges','contagion','influence','replication','prediction-limits','closing'];
 const problems=[];
 for(const w of [400,1280]) for(const theme of ['light','dark']){
  const pg=await b.newPage();const errs=[];
  pg.on('console',m=>{if(m.type()==='error')errs.push(m.text())});pg.on('pageerror',e=>errs.push('PAGEERROR '+e.message));
  await pg.setViewport({width:w,height:900,deviceScaleFactor:2});
  await pg.emulateMediaFeatures([{name:'prefers-color-scheme',value:theme},{name:'prefers-reduced-motion',value:'reduce'}]);
  await pg.goto(url,{waitUntil:'networkidle0'});
  for(const id of ids){
   await pg.evaluate(h=>{location.hash=h},id);await new Promise(r=>setTimeout(r,150));
   const res=await pg.evaluate(id=>{
     const L=window.__modelLab;const m=L.models.find(x=>x.id===id);let t=null;
     const t0=performance.now();if(m){t=L.step(id,6);}const dt=performance.now()-t0;
     const view=document.getElementById('view-'+id);
     const cvs=[...view.querySelectorAll('canvas')].map(c=>{const ctx=c.getContext('2d');const d=ctx.getImageData(0,0,c.width,c.height).data;const set=new Set();for(let i=0;i<d.length;i+=16*4)set.add(d[i]+','+d[i+1]+','+d[i+2]);return {id:c.id,w:c.width,h:c.height,colors:set.size};});
     return {t,dt:Math.round(dt),overflow:document.documentElement.scrollWidth-window.innerWidth,cvs,hidden:view.hidden};
   },id);
   const bad=res.cvs.filter(c=>c.colors<3||c.w<10);
   if(res.overflow>0||bad.length||res.hidden)problems.push({w,theme,id,overflow:res.overflow,bad,hidden:res.hidden});
   if(theme==='light'&&w===1280)console.log(id,'steps->',res.t,'ms',res.dt,res.cvs.map(c=>c.colors).join('/'));
   if((w===400&&['skyrule-network','uplift','overview'].includes(id))||(w===1280&&['ising','skyrule-network','overview','replication','closing'].includes(id))){
     await pg.screenshot({path:path.join(__dirname,`shot-${w}-${theme}-${id}.png`),fullPage:true});
   }
  }
  // also test controls: click run/pause/reset/step buttons on uplift; change a select
  await pg.evaluate(()=>{location.hash='nudges'});await new Promise(r=>setTimeout(r,100));
  await pg.click('#nudges-step');await pg.select('#nudges-rule','all');await pg.click('#nudges-run');await new Promise(r=>setTimeout(r,500));await pg.click('#nudges-pause');
  await pg.evaluate(()=>{location.hash='skyrule-network'});await new Promise(r=>setTimeout(r,100));
  await pg.click('#skyrule-network-add');await pg.click('#skyrule-network-consent0');await pg.click('#skyrule-network-del0');await pg.click('#skyrule-network-step');
  await pg.evaluate(()=>{location.hash='ising'});await pg.click('#ising-pulse-up');await pg.click('#ising-step');
  if(errs.length)problems.push({w,theme,errs});
  await pg.close();
 }
 console.log('PROBLEMS',JSON.stringify(problems,null,1));
 console.log('size',fs.statSync(path.join(__dirname,'model_lab.html')).size);
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
