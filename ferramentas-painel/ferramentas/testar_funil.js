// Percorre o funil do Manifestation como um iPhone dos EUA: o link do Face, o quiz, as 3 cartas, o vídeo (anda mesmo?), o botão e a tela de pagamento (01/01/2027; o aluno:
// "Entra no meu link ai e deixa rodar, veja se esta tudo certo. O funil todo, os videos, a pagina do checkout"). Não preenche cartão nem compra. Conta 1 clique no Tracker a cada uso.
// Uso: mkdir <pasta nova>; cd <pasta nova>; node <repo>/ferramentas-painel/ferramentas/testar_funil.js ["<link>"]   (~90 s; as telas saem em t01.png, t02.png…)
// Precisa liberados: app.auralyapp.com, quiz.auralyapp.com, yqfziwwcfwbeuvxdingq.supabase.co, scripts.converteai.net, cdn.converteai.net. O rastreador responde 404 a este acesso: não é erro do funil.
const { chromium, devices } = require('playwright'); const fs=require('fs');
(async()=>{
 const L=process.argv[2]||'https://app.auralyapp.com/6a90ad82719e8d2b35da8a7c?rt_ad=norakensleytarot&utm_source=facebook&utm_content=FACE&aff=dl7zx6ks';
 const b=await chromium.launch(); const c=await b.newContext({...devices['iPhone 13'],locale:'en-US',timezoneId:'America/New_York'}); const p=await c.newPage();
 const H={},F={},E=[]; p.on('request',r=>{try{const h=new URL(r.url()).host;H[h]=(H[h]||0)+1}catch(e){}}); p.on('requestfailed',r=>{try{const h=new URL(r.url()).host;F[h]=r.failure()?.errorText}catch(e){}}); p.on('pageerror',e=>E.push('JS '+String(e).slice(0,160))); p.on('response',r=>{const u=r.url(); if(r.status()>=400)E.push(r.status()+' '+u.slice(0,110)); if(u.includes('/view?')||u.includes('/click?')||u.includes('preclick'))console.log('   tracker',r.status(),u.slice(0,90))});
 const t=Date.now(); await p.goto(L,{waitUntil:'domcontentloaded',timeout:40000}); await p.waitForTimeout(3000); console.log("abriu em",Date.now()-t-3000,'ms',p.url().split('?')[0]);
 let n=0; const foto=async(q)=>{n++; const x=(await p.evaluate(()=>document.body.innerText)).replace(/✦\s*/g,'').replace(/\s+/g,' ').trim(); console.log(`\n== ${n} ${q} [${p.url().split('?')[0]}]\n`,x.slice(0,900)); await p.screenshot({path:`t${String(n).padStart(2,'0')}.png`}); return x};
 await foto('capa');
 for(let i=0;i<7;i++){ const B=p.locator('button').filter({hasText:'✦'}); const k=await B.count(); if(!k)break; const x=await p.evaluate(()=>document.body.innerText); if(/3 of 3/.test(x))break; await B.nth(Math.min(i,k-1)).click({timeout:4000}).catch(()=>{}); await p.waitForTimeout(1300);}
 await p.waitForTimeout(2500); await foto('3 cartas');
 const clica=async(re)=>{const B=p.getByRole('button',{name:re}); const k=await B.count(); for(let i=0;i<k;i++){ if(await B.nth(i).isVisible().catch(()=>false)){await B.nth(i).click({timeout:5000}).catch(e=>console.log('clique',String(e).slice(0,90)));return true}} return false};
 await clica(/REVEAL|MESSAGE|GET MY/i); await p.waitForTimeout(3500); let ant=await foto('depois do botão');

 for(let g=0;g<12;g++){
  if(await p.locator('video,vturb-smartplayer,[id^=vid-],[id^=vid_],iframe').count()){console.log('   >>> tem vídeo/iframe'); break}
  if(await p.locator('input:visible').count()){console.log('   >>> pede texto'); break}
  const op=await p.evaluate(()=>{const o=[...document.querySelectorAll('*')].filter(e=>e.offsetParent&&getComputedStyle(e).cursor==='pointer'&&(e.innerText||'').trim()&&!/terms|privacy/i.test(e.innerText)); const f=o.filter(e=>!o.some(x=>x!==e&&e.contains(x))); f.forEach((e,i)=>e.setAttribute('data-op',i)); return f.map(e=>e.innerText.trim().replace(/\s+/g,' ').slice(0,50))});
  console.log('   opções:',op); if(!op.length){await p.waitForTimeout(3500); const y=await foto('espera'); if(y===ant&&g>6)break; ant=y; continue}
  await p.locator('[data-op="0"]').first().click({timeout:4000}).catch(e=>console.log('clique',String(e).slice(0,90))); await p.waitForTimeout(3800); ant=await foto('passo'); }

 const vid=async()=>p.evaluate(()=>{const f=(r)=>{let o=[...r.querySelectorAll('video')]; r.querySelectorAll('*').forEach(e=>{if(e.shadowRoot)o=o.concat(f(e.shadowRoot))}); return o}; return f(document).map(v=>({t:+v.currentTime.toFixed(1),dur:+(v.duration||0).toFixed(1),pausado:v.paused,mudo:v.muted,pronto:v.readyState}))});
 console.log('VÍDEO agora',await vid()); await p.waitForTimeout(4000); console.log('VÍDEO 4 s depois',await vid());
 console.log('perfil e segundo do botão',await p.evaluate(()=>window.TM_PERFIL?{cod:window.TM_PERFIL.cod,pitch:window.TM_PERFIL.pitch}:null));
 if(await p.evaluate(()=>typeof window.revealNow==='function')){await p.evaluate(()=>window.revealNow()); await p.waitForTimeout(1500); await foto('botão do vídeo revelado'); const cta=p.locator('#vsCta button:visible,#vsCta a:visible'); console.log('   botões',await cta.allInnerTexts()); await cta.first().click({timeout:5000}).catch(e=>console.log('clique',String(e).slice(0,120))); await p.waitForTimeout(9000); await foto('pagamento'); await p.screenshot({path:'pagamento-inteiro.png',fullPage:true}); console.log('   quadros',p.frames().map(f=>f.url().slice(0,90)));}
 console.log('hosts',H,'\nfalhou',F,'\nerros',[...new Set(E)].slice(0,14)); console.log('URL FINAL',p.url().slice(0,400)); await b.close();
})();
