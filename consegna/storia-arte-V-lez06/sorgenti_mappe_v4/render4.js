// uso: node render4.js check <html> <outprefix> | frames <html> - fps total
const { chromium } = require('playwright');
(async()=>{
  const [mode,html,out,fps,total]=process.argv.slice(2);
  const br=await chromium.launch({args:['--no-sandbox','--font-render-hinting=none','--disable-gpu']});
  const pg=await br.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
  pg.on('console',m=>console.error('console:',m.text()));
  await pg.goto('file://'+html);
  await pg.waitForFunction('window.READY===true',null,{timeout:120000});
  if(mode==='check'){
    const n=await pg.evaluate('PG.length');
    for(let i=0;i<n;i++){
      await pg.evaluate(`showPage(${i})`);
      const c=await pg.evaluate(`checks(${i})`);
      console.log('PAGINA',i,JSON.stringify(c));
      await pg.screenshot({path:`${out}_p${i}.png`});
    }
  } else if(mode==='still'){
    for(const t of total.split(',')){await pg.evaluate(`render(${t})`);await pg.screenshot({path:`${out}_t${t}.png`});}
  } else {
    const n=parseInt(total),f=parseFloat(fps);let last=null,lastSig=null;
    for(let i=0;i<n;i++){
      const sig=await pg.evaluate(`render(${i/f})`);
      if(sig!==lastSig){last=await pg.screenshot({type:'jpeg',quality:95});lastSig=sig;}
      process.stdout.write(last);
    }
  }
  await br.close();
})();
