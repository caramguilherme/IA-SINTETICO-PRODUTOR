// Abre cada painel no Chromium e mostra os erros da página ("nenhum" = o painel abre certo).
// Uso, na pasta do repositório: node ferramentas-painel/conferir-painel.js PAINEL-NORA47.html PAINEL-NORA48.html
// 30/11/2026 (regra 11.9 do REGRAS-DA-NORA.md, decisão do aluno: "o painel virou regra agora… quando tiver mais de uma colagem… separado por partes,
// com prompts de aviso separados"): painel com 2 ou mais colagens só passa com 1 aviso do Muse por colagem (com a imagem e os nomes dos arquivos dela)
// e sem "1 colagem só" nos campos da Central.
const fs=require('fs');
const {chromium}=require('playwright');

function regraColagens(f){
  const errs=[];
  const lin=fs.readFileSync(f,'utf8').split('\n').find(l=>l.startsWith('const PACOTE = '));
  if(!lin||lin.trim()==='const PACOTE = null;')return errs;
  let P;try{P=JSON.parse(lin.slice('const PACOTE = '.length).trim().replace(/;$/,''));}catch(e){return ['PACOTE ilegível: '+e.message];}
  const ct=P.central||{};const cols=ct.colagens||[];
  if(cols.length<2)return errs;
  const ag=ct.agente||{};const avs=ag.avisos||[];
  if(avs.length!==cols.length)errs.push(`regra 11.9: ${cols.length} colagens e ${avs.length} avisos do Muse (precisa 1 por colagem)`);
  const nomes=i=>(P.videos||[])[i]?.arquivo||'';
  cols.forEach((c,k)=>{const a=avs[k];if(!a)return;
    if(!a.imagem)errs.push(`regra 11.9: o aviso da colagem ${k+1} não diz a imagem a anexar`);
    const faltam=(c.takes||[]).map(nomes).filter(n=>n&&!(a.texto||'').includes(n));
    if(faltam.length)errs.push(`regra 11.9: o aviso da colagem ${k+1} não tem o nome de ${faltam.length} take(s) dela (${faltam.slice(0,3).join(', ')})`);
    (c.takes||[]).forEach(i=>{const out=avs.findIndex((o,j)=>j!==k&&(o.texto||'').includes(nomes(i)+','));if(nomes(i)&&out>=0)errs.push(`regra 11.9: o take ${nomes(i)} aparece também no aviso da colagem ${out+1}`);});
  });
  for(const sc of ct.config||[])for(const cp of sc.campos||[])if(/1 colagem só/.test(cp.valor||''))errs.push(`regra 11.9: o campo “${cp.campo}” da Central diz “1 colagem só”`);
  return errs;
}

(async()=>{const b=await chromium.launch();
for(const f of process.argv.slice(2)){const pg=await b.newPage();const errs=regraColagens(f);pg.on('pageerror',e=>errs.push(e.message));pg.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await pg.goto('file://'+process.cwd()+'/'+f);await pg.waitForTimeout(200);console.log(f,'ERR:',errs.join('|')||'nenhum');await pg.close();}
await b.close();})();
