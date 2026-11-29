const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs');
(async()=>{ const d=__dirname; fs.mkdirSync(d+'/out',{recursive:true});
 const ids=process.argv.slice(2).map(Number); const list=ids.length?ids:[...Array(15).keys()].map(i=>i+1);
 const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1350}});
 await p.goto('file://'+d+'/creatives.html',{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready);
 for(const n of list) await p.locator('#p'+n).screenshot({path:`${d}/out/post${String(n).padStart(2,'0')}.png`});
 await b.close(); console.log('rendered',list.join(','));})();
