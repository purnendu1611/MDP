const { chromium } = require('playwright');
const fs = require('fs');
const name = process.argv[2];
const OUT = `/tmp/claude-0/s/402485810102/scratchpad/clips/${name}`;
const CURSOR = `
(()=>{const add=()=>{if(document.getElementById('__cur'))return;const c=document.createElement('div');c.id='__cur';
c.innerHTML='<svg width="30" height="30" viewBox="0 0 24 24"><path d="M3 2l7 19 2.6-7.4L20 11z" fill="#fff" stroke="#111" stroke-width="1.6" stroke-linejoin="round"/></svg>';
c.style.cssText='position:fixed;left:-50px;top:-50px;z-index:2147483647;pointer-events:none;filter:drop-shadow(0 2px 3px rgba(0,0,0,.35))';
const r=document.createElement('div');r.id='__ring';r.style.cssText='position:fixed;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;border:3px solid #ff3b6b;z-index:2147483646;pointer-events:none;opacity:0';
document.documentElement.appendChild(c);document.documentElement.appendChild(r);
addEventListener('mousemove',e=>{c.style.left=e.clientX-3+'px';c.style.top=e.clientY-2+'px'},true);
addEventListener('mousedown',e=>{r.style.left=e.clientX+'px';r.style.top=e.clientY+'px';r.animate([{opacity:1,transform:'scale(.4)'},{opacity:0,transform:'scale(1.8)'}],{duration:500})},true);};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',add);else add();setInterval(add,500);})();`;

const S = {
  dts: { url:'https://designed-to-scale.vercel.app/', ready: async p=>{await p.waitForTimeout(4000);},
    run: async (p,h)=>{ await h.idle(1200);
      for (let i=0;i<4;i++){ await h.click(p.getByRole('button',{name:/^Next/}).first()); await h.idle(2300);} } },
  proto: { url:'https://protocol-explorer-alpha.vercel.app/', ready: async p=>{await p.waitForTimeout(4000);},
    run: async (p,h)=>{ await h.idle(800); await h.click(p.getByRole('button',{name:'PLAY',exact:true})); await h.idle(5500);
      await h.click(p.getByRole('button',{name:'SEQUENCE',exact:true})); await h.idle(4500);} },
  elec: { url:'https://electronics-101-six.vercel.app/', ready: async p=>{await p.waitForTimeout(75000);},
    run: async (p,h)=>{ await h.idle(800);
      await h.xy(462,426); await h.idle(2000);
      await h.xy(462,426); await h.idle(1800);
      await h.xy(170,660); await h.idle(900);
      await h.xy(170,660); await h.idle(1200);
      await h.xy(240,845); await h.idle(1800);
      await h.xy(505,775); await h.idle(2600);} },
  ard: { url:'https://learn-arduino-red.vercel.app/', ready: async p=>{await p.waitForTimeout(60000);},
    run: async (p,h)=>{ await h.idle(800);
      await h.click(p.getByRole('button',{name:'MICROCONTROLLER',exact:true})); await h.idle(1800);
      await h.click(p.locator('li').filter({hasText:/Blink an LED/i})); await h.idle(3200);
      await h.click(p.getByRole('button',{name:'Show current flow'})); await h.idle(2200);
      await h.click(p.getByRole('button',{name:'EXAMPLE',exact:true})); await h.idle(1200);
      await h.click(p.getByRole('button',{name:'Turn right'})); await h.idle(2000);} },
  rover: { url:'https://roverkit.vercel.app/', ready: async p=>{await p.waitForTimeout(8000);},
    run: async (p,h)=>{ await h.idle(800);
      await h.click(p.getByRole('button',{name:/^Next: /})); await h.idle(2000);
      await h.click(p.getByRole('button',{name:/^Next: /})); await h.idle(2000);
      await h.click(p.getByRole('button',{name:/^Next: /})); await h.idle(2400);
      await h.click(p.getByRole('button',{name:/Exploded view/})); await h.idle(3000);} },
  algo: { url:'https://byte-sized-algorithms.vercel.app/#/two-pointers', ready: async p=>{await p.waitForTimeout(4000);},
    run: async (p,h)=>{ await h.idle(1000);
      for (let i=0;i<4;i++){ await h.click(p.getByRole('button',{name:/^Next/}).first()); await h.idle(2400);} } },
};

(async()=>{
  const cfg=S[name];
  fs.rmSync(OUT,{recursive:true,force:true}); fs.mkdirSync(OUT,{recursive:true});
  const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});
  const ctx=await b.newContext({viewport:{width:540,height:960},deviceScaleFactor:2});
  await ctx.addInitScript(CURSOR);
  const p=await ctx.newPage();
  p.on('pageerror',e=>console.log('pageerror',e.message.slice(0,100)));
  await p.goto(cfg.url,{waitUntil:'domcontentloaded',timeout:60000});
  await cfg.ready(p);
  let mx=470,my=700; await p.mouse.move(mx,my);
  const cdp=await ctx.newCDPSession(p); const frames=[];
  cdp.on('Page.screencastFrame',async f=>{frames.push({t:f.metadata.timestamp,d:f.data}); try{await cdp.send('Page.screencastFrameAck',{sessionId:f.sessionId});}catch(e){}});
  await cdp.send('Page.startScreencast',{format:'jpeg',quality:88,maxWidth:1080,maxHeight:1920,everyNthFrame:1});
  const T0=Date.now()/1000; const clicks=[];
  const h={ idle: ms=>p.waitForTimeout(ms),
    xy: async (tx,ty)=>{ const n=18; for(let i=1;i<=n;i++){const e=i/n,k=e<.5?2*e*e:1-Math.pow(-2*e+2,2)/2; await p.mouse.move(mx+(tx-mx)*k,my+(ty-my)*k); await p.waitForTimeout(16);}
        mx=tx;my=ty; await p.waitForTimeout(120); clicks.push(Date.now()/1000); await p.mouse.down(); await p.waitForTimeout(80); await p.mouse.up(); },
    click: async (loc,scroll)=>{ try{ loc=loc.filter({visible:true}).first();
        if(scroll) await loc.scrollIntoViewIfNeeded({timeout:3000});
        const bb=await loc.boundingBox({timeout:4000}); if(!bb){console.log('nobox');return;}
        const tx=bb.x+bb.width/2, ty=bb.y+bb.height/2; const n=18;
        for(let i=1;i<=n;i++){const e=i/n, k=e<.5?2*e*e:1-Math.pow(-2*e+2,2)/2; await p.mouse.move(mx+(tx-mx)*k,my+(ty-my)*k); await p.waitForTimeout(16);}
        mx=tx;my=ty; await p.waitForTimeout(120); clicks.push(Date.now()/1000); await p.mouse.down(); await p.waitForTimeout(80); await p.mouse.up();
      }catch(e){console.log('click fail',e.message.split('\n')[0].slice(0,120));} } };
  await cfg.run(p,h);
  await p.waitForTimeout(300);
  await cdp.send('Page.stopScreencast');
  const T1=Date.now()/1000;
  // write frames + concat list
  let list='';
  frames.forEach((f,i)=>{const fn=`${OUT}/f${String(i).padStart(5,'0')}.jpg`;fs.writeFileSync(fn,Buffer.from(f.d,'base64'));
    const next=i+1<frames.length?frames[i+1].t:T1; list+=`file '${fn}'\nduration ${Math.max(0.001,next-f.t).toFixed(4)}\n`;});
  list+=`file '${OUT}/f${String(frames.length-1).padStart(5,'0')}.jpg'\n`;
  fs.writeFileSync(`${OUT}/list.txt`,list); fs.writeFileSync(`${OUT}/clicks.json`,JSON.stringify(clicks.map(c=>+(c-frames[0].t).toFixed(3))));
  console.log(name,'frames',frames.length,'dur',(T1-frames[0].t).toFixed(2));
  await b.close();
})();
