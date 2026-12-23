// Abre cada painel no Chromium e mostra os erros da página ("nenhum" = o painel abre certo).
// Uso, na pasta do repositório: node arquivo/paineis/scripts/conferir-painel.js PAINEL-NORA47.html PAINEL-NORA48.html
// 30/11/2026 (regra 11.9 do REGRAS-DA-NORA.md, decisão do aluno: "o painel virou regra agora… quando tiver mais de uma colagem… separado por partes,
// com prompts de aviso separados"): painel com 2 ou mais colagens só passa com 1 aviso do Muse por colagem (com a imagem e os nomes dos arquivos dela)
// e sem "1 colagem só" nos campos da Central.
// 01/12/2026 (regra 4b do REGRAS-DA-NORA.md, decisão do aluno: "eu acho interessante da gente usar… isso ta registrado nas regras? vc nao vai esquecer
// novamente ne?"): do nora90 em diante, o pacote aponta para a pasta copy-ia/<data>-<base>/ (campo copyIA) com os 3 prompts da aula de copy com IA
// rodados: 1-ESTRUTURA-INVISIVEL.md, 2-MODELAGEM.md (com o Gancho A e o B) e 3-VARIACOES.md (20 ganchos, 5 corpos e 2 CTAs). Sem isso, o painel não passa.
const fs=require('fs');
const path=require('path');
const {chromium}=require('playwright');
const RAIZ=path.resolve(__dirname,'../../..');

function lerPacote(f){
  const lin=fs.readFileSync(f,'utf8').split('\n').find(l=>l.startsWith('const PACOTE = '));
  if(!lin||lin.trim()==='const PACOTE = null;')return {P:null};
  try{return {P:JSON.parse(lin.slice('const PACOTE = '.length).trim().replace(/;$/,''))};}catch(e){return {erro:'PACOTE ilegível: '+e.message};}
}

function regraColagens(P){
  const errs=[];
  if(!P)return errs;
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

function regraCopyIA(f,P){
  const errs=[];
  const m=path.basename(f).match(/^PAINEL-NORA(\d+)/i);
  const aq=/^PAINEL-NORAAQ\d+/i.test(path.basename(f));   // 03/12: os aquecimentos (noraaq01 a noraaq09) também passam pela 4b
  if((!aq&&(!m||Number(m[1])<90))||!P)return errs;
  if(!P.copyIA){errs.push('regra 4b: o pacote não aponta para a pasta copy-ia/ (campo copyIA): rode os 3 prompts da aula de copy com IA antes do painel');return errs;}
  const pasta=path.resolve(RAIZ,P.copyIA);
  const ler=n=>{const p=path.join(pasta,n);return fs.existsSync(p)?fs.readFileSync(p,'utf8'):null;};
  const a=ler('1-ESTRUTURA-INVISIVEL.md'),b=ler('2-MODELAGEM.md'),c=ler('3-VARIACOES.md');
  if(!a||a.length<1500)errs.push(`regra 4b: falta ou está curto o ${P.copyIA}/1-ESTRUTURA-INVISIVEL.md`);
  if(!b||b.length<1500||!/gancho a/i.test(b)||!/gancho b/i.test(b))errs.push(`regra 4b: falta, está curto ou não tem o Gancho A e o B o ${P.copyIA}/2-MODELAGEM.md`);
  if(!c){errs.push(`regra 4b: falta o ${P.copyIA}/3-VARIACOES.md`);return errs;}
  const ganchos=c.split('\n').filter(l=>/^\s*\|/.test(l)&&!/^\s*\|\s*:?-{2,}/.test(l)&&!/c[óo]digo/i.test(l)).length;
  const corpos=[1,2,3,4,5].filter(n=>new RegExp('CORPO '+n,'i').test(c)).length;
  if(ganchos<20||corpos<5||!/CTA 1/i.test(c)||!/CTA 2/i.test(c))errs.push(`regra 4b: o ${P.copyIA}/3-VARIACOES.md não tem os 20 ganchos, os 5 corpos e os 2 CTAs (achei ${ganchos} linhas de gancho e ${corpos} corpos)`);
  // 04/12 (o aluno: "pode rodar ja no nora92 em diante"): a 4ª etapa, a potencialização, com uma seção "## <painel>" por painel
  const nome=path.basename(f).replace(/^PAINEL-/i,'').replace(/\.html$/i,'').toLowerCase();
  if(aq||Number(m[1])>=92){const d=ler('4-POTENCIALIZACAO.md');
    if(!d||!new RegExp('^## '+nome+'\\s*$','mi').test(d))errs.push(`regra 4b (4ª etapa): falta a seção "## ${nome}" no ${P.copyIA}/4-POTENCIALIZACAO.md (o prompt de potencialização do Iorhan)`);}
  return errs;
}

// 02/12/2026 (regra 10.13 do REGRAS-DA-NORA.md; o aluno: "se é uma regra, tem que ser lida antes de fazer as coisas"): a fala de cada take
// do Muse, do nora91 em diante. O nora89 e o nora90 erraram exatamente nos takes com a mesma palavra em 2 frases ("seal… seal", "reading…
// reading") e na abertura curta antes da vírgula ("In seven minutes,", "One more thing,"); e o aviso do Muse tem que dar a contagem de palavras.
const PARADA=new Set(("a an the and or but so if to of in on at for with this that that's it is are you your you're i me my her she he his we our "+
  "they their be been was were will would can could do does did not no just as by from up out about there there's what who whose which when how all one").split(' '));
function regraMuse(f,P){
  const errs=[];
  const m=path.basename(f).match(/^PAINEL-NORA(\d+)/i);
  const aq=/^PAINEL-NORAAQ\d+/i.test(path.basename(f));   // 03/12: os aquecimentos também passam pela 10.13
  if((!aq&&(!m||Number(m[1])<91))||!P)return errs;
  (P.videos||[]).forEach(v=>{
    const t=(v.fala||'').trim(); if(!t)return;
    const frs=t.split(/(?<=[.!?])\s+/).filter(Boolean);
    const conj=frs.map(x=>new Set((x.toLowerCase().replace(/’/g,"'").match(/[a-z']+/g)||[]).filter(w=>!PARADA.has(w))));
    for(let a=0;a<conj.length;a++)for(let b=a+1;b<conj.length;b++){const rep=[...conj[a]].filter(w=>conj[b].has(w));
      if(rep.length)errs.push(`regra 10.13: ${v.rotulo} repete “${rep.join(', ')}” em 2 frases do mesmo take`);}
    const ab=t.match(/^([^,.!?]+),\s+(.+)$/);
    // 06/12 ~02h05, a exceção da 10.13b: nas copies da outra IA, o "Love, abundance, peace, purpose." e o "Three cards," abrem o take como ela escreveu
    const exc=/^(Love, abundance, peace, purpose\.|Three cards,)/.test(t);
    if(ab&&!exc&&ab[1].trim().split(/\s+/).length<=3&&ab[2].trim().split(/\s+/).length>4)errs.push(`regra 10.13: ${v.rotulo} abre com “${ab[1]},” (abertura curta antes da vírgula)`);
    // 06/12: os dois-pontos (a trava nova) valem do nora92 em diante e nos aquecimentos; o nora91 já foi ao ar com 1 (o T11) e não se gera de novo
    if((aq||Number(m[1])>=92)&&/:/.test(t))errs.push(`regra 10.13: ${v.rotulo} tem dois-pontos na fala (o Muse lê “brief pause” em voz alta; LICOES 30/11)`);
  });
  const ag=(P.central&&P.central.agente)||{};
  const avisos=[ag.aviso||'',...(ag.avisos||[]).map(a=>a.texto||'')].join(' ');   // 1 colagem: o aviso; várias (11.9): 1 aviso por colagem
  if(!/WORD COUNT/.test(avisos)||!/has exactly \d+ words/.test(avisos))errs.push('regra 10.13: o aviso do Muse não dá a contagem de palavras de cada Prompt');
  return errs;
}

// 04/12/2026 (regra 12.4b; o aluno: "toda vez que eu te mandar esses vídeos de mineração, já… travar uma regra pra você sempre analisar… em que
// momento que os sons entram, qual som é, pra gente poder ter ele na galeria… na hora da edição, você já sabe certinho onde colocar"): o painel de
// uma cópia da mineração (o campo mineracao, ou o copyIA de uma pasta "-mineracao") só passa com o som/ONDE-ENTRAM-OS-SONS.md da mineração, com a
// seção "## Na Nora" e uma linha que comece pelo nome do painel em negrito ("- **nora92" ou "- **noraaq01"; os aquecimentos podem vir numa linha
// só, "noraaq01 a noraaq09"), e com a mineração na galeria (ferramentas-painel/ferramentas/sons/galeria-mineracao/GALERIA.md).
function regraSonsMineracao(f,P){
  const errs=[];
  if(!P)return errs;
  const min=P.mineracao||(P.copyIA&&/-mineracao\/?$/.test(P.copyIA)?'referencias-virais/'+path.basename(P.copyIA):null);
  if(!min)return errs;
  const nome=path.basename(f).replace(/^PAINEL-/i,'').replace(/\.html$/i,'').toLowerCase();
  const mapaP=path.resolve(RAIZ,min,'som','ONDE-ENTRAM-OS-SONS.md');
  if(!fs.existsSync(mapaP)){errs.push(`regra 12.4b: falta o ${min}/som/ONDE-ENTRAM-OS-SONS.md (rode o galeria_sons.py na mineração)`);return errs;}
  const mapa=fs.readFileSync(mapaP,'utf8');
  const na=mapa.split(/^## Na Nora/m)[1];
  if(!na)errs.push(`regra 12.4b: o ${min}/som/ONDE-ENTRAM-OS-SONS.md não tem a seção "## Na Nora"`);
  else{
    const aqn=nome.match(/^noraaq(\d+)$/);
    const faixa=aqn&&[...na.matchAll(/noraaq(\d+)\s+a\s+noraaq(\d+)/gi)].some(x=>Number(aqn[1])>=Number(x[1])&&Number(aqn[1])<=Number(x[2]));
    if(!faixa&&!new RegExp('^- \\*\\*'+nome+'\\b','mi').test(na))errs.push(`regra 12.4b: falta a linha do ${nome} na seção "Na Nora" do ${min}/som/ONDE-ENTRAM-OS-SONS.md (os sons dele e o take, ou "nenhum som")`);}
  const galP=path.resolve(RAIZ,'ferramentas-painel/ferramentas/sons/galeria-mineracao/GALERIA.md');
  const data=path.basename(min).slice(0,10);
  if(!fs.existsSync(galP)||!new RegExp('^## '+data,'m').test(fs.readFileSync(galP,'utf8')))errs.push(`regra 12.4b: a mineração de ${data} não está na galeria dos sons (GALERIA.md): rode o galeria_sons.py`);
  return errs;
}

// 04/12/2026 (regra 3.9 do REGRAS-DA-NORA.md; o Caio1094 em DM: "quando passa a data não entrega mais"; o aluno: "pode sim, isso vira regra"): sem data
// com prazo no que vai para o vídeo e para o post (a fala, a caixa do topo, as legendas, os comentários e o story): nada de mês com dia ("December
// seventh", "DECEMBER 7TH"), dia da semana com prazo ("before Saturday", "this Sunday") ou data em número ("12/12"); o mês sozinho só no próprio mês do
// post. Do nora92 em diante e nos aquecimentos. Nos campos com nota em português, só o que está entre aspas “…”.
const MESES=['january','february','march','april','may','june','july','august','september','october','november','december'];
const ORD='first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth|thirteenth|fourteenth|fifteenth|sixteenth|seventeenth|eighteenth|nineteenth|twentieth|twenty-\\w+|thirtieth|thirty-first';
const RE_MESDIA=new RegExp('\\b('+MESES.join('|')+')\\s+(\\d{1,2}(st|nd|rd|th)?|'+ORD+')\\b','i');
const RE_DIADIA=new RegExp('\\b(\\d{1,2}(st|nd|rd|th)|'+ORD+')\\s+of\\s+('+MESES.join('|')+')\\b','i');
const RE_SEMANA=/\b(before|on|by|until|till|this|next)\s+(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b/i;
const RE_NUM=/\b\d{1,2}\/\d{1,2}(\/\d{2,4})?\b/;
function regraSemData(f,P){
  const errs=[];
  const m=path.basename(f).match(/^PAINEL-NORA(\d+)/i);
  const aq=/^PAINEL-NORAAQ\d+/i.test(path.basename(f));
  if((!aq&&(!m||Number(m[1])<92))||!P)return errs;
  const R=P.roteiro||{};
  const ingles=[];   // [onde, texto]
  // 13/12 ~13h10, a exceção decidida pelo aluno (a 3.1b d, "2A"): no nora99 (a Família no céu, 100% igual), as datas do dia do post ficam na fala dos
  // takes só do Insta, como na original; as legendas, os comentários, o story e os takes do Face seguem sem data.
  const exc39=/^PAINEL-NORA99\.html$/i.test(path.basename(f));
  (P.videos||[]).forEach(v=>{if(!(exc39&&/só Insta/.test(v.rotulo||'')))ingles.push([v.rotulo,v.fala||'']);});
  ingles.push(['a legenda do Insta',R.descricao_instagram||''],['a legenda do Face',R.descricao_face||'']);
  const cf=P.comentario_fixado||{};ingles.push(['o comentário fixado do Insta',cf.insta||''],['o comentário da Página',cf.face||'']);
  const rf=P.respostas_face||{};[...(rf.comentario||[]),...(rf.insta||[])].forEach(x=>ingles.push(['as respostas aos comentários',x]));
  const aspas=t=>(String(t||'').match(/“[^”]+”/g)||[]).join(' ');
  const tt=P.texto_tela||{};ingles.push(['o texto na tela',aspas(tt.hook)+' '+aspas(tt.hook_alt)]);
  ((P.mapa_tela||{}).estilos||[]).forEach(e=>ingles.push(['o texto na tela',aspas(e.obs)]));
  ingles.push(['o story',aspas((P.story||{}).nota)]);
  const mp=(R.titulo||'').match(/\b\d{1,2}\/(\d{1,2})\b/);const mesPost=mp?Number(mp[1]):0;
  for(const [onde,t] of ingles){if(!t)continue;
    for(const re of [RE_MESDIA,RE_DIADIA,RE_SEMANA,RE_NUM]){const x=t.match(re);if(x)errs.push(`regra 3.9: ${onde} tem data com prazo (“${x[0]}”)`);}
    if(mesPost)MESES.forEach((n,i)=>{if(i+1!==mesPost&&new RegExp('\\b'+n+'\\b','i').test(t)&&!(n==='may'))errs.push(`regra 3.9: ${onde} fala de ${n}, fora do mês do post`);});
  }
  return errs;
}

(async()=>{const b=await chromium.launch();
// 04/12/2026 (regra 10.14; o aluno: "isso virou regra/trava? na hr de montar os paineis"): sem suspiro e com a boca colada na fala, no aviso do Muse e no
// prompt de consistência de voz da Central, do nora92 em diante e nos aquecimentos.
function regraSuspiro(f,P){
  const errs=[];
  const m=path.basename(f).match(/^PAINEL-NORA(\d+)/i);
  const aq=/^PAINEL-NORAAQ\d+/i.test(path.basename(f));
  if((!aq&&(!m||Number(m[1])<92))||!P||!P.central)return errs;
  const avisos=[P.central.agente&&P.central.agente.aviso].concat((P.central.agente&&P.central.agente.avisos||[]).map(a=>a.texto)).filter(Boolean);
  if(!avisos.length)errs.push('regra 10.14: o painel não tem o aviso do Muse');
  avisos.forEach((a,i)=>{
    if(!/No sighs, no audible breaths/.test(a))errs.push(`regra 10.14: o aviso do Muse ${i+1} não pede "No sighs, no audible breaths…"`);
    if(!/lips are perfectly synced to every word/.test(a))errs.push(`regra 10.14: o aviso do Muse ${i+1} não pede os lábios colados na fala`);});
  const voz=[];for(const sc of P.central.config||[])for(const c of sc.campos||[])if(/^Prompt de consist[êe]ncia de voz/.test(c.campo||''))voz.push(c.copiar||'');
  if(!voz.length)errs.push('regra 10.14: falta o prompt de consistência de voz da Central');
  voz.forEach(v=>{
    if(!/\(silent: no sighs, no audible breaths\)/.test(v))errs.push('regra 10.14: o prompt de consistência de voz não marca a pausa como "(silent: no sighs, no audible breaths)"');
    if(!/lips are perfectly synced to every word/.test(v))errs.push('regra 10.14: o prompt de consistência de voz não pede os lábios colados na fala');});
  // 10/12 (regra 10.14 d; o nora93 saiu com suspiros): o perfil de voz da Central sem "real breathing" e com o "No sighs", do nora94 em diante e nos aquecimentos
  if(aq||Number(m[1])>=94){
    const perf=[];for(const sc of P.central.config||[])for(const c of sc.campos||[])if(/^Perfil de voz/.test(c.campo||''))perf.push(c.copiar||'');
    if(!perf.length)errs.push('regra 10.14: falta o perfil de voz da Central');
    perf.forEach(v=>{
      if(/breathing/i.test(v))errs.push('regra 10.14: o perfil de voz da Central pede respiração ("breathing")');
      if(!/No sighs, no audible breaths/.test(v))errs.push('regra 10.14: o perfil de voz da Central não pede "No sighs, no audible breaths…"');});
  }
  return errs;
}

// 09/12/2026 (regra 10.15; o aluno: "ja vai aprendendo esses erros do muse, pra vc salvar e fazer uma regra disso"): as mãos e os objetos no Muse.
// Nenhum take pega um objeto pequeno para mostrar à câmera e devolver (o Muse joga, dobra ou troca de mão); a carta que vira, vira nos dedos, à vista,
// no mesmo lugar, e só existe uma; nenhum take dos que começam na imagem B ou C aponta, toca ou levanta o reloginho, o celular ou o papel.
function regraMaos(f,P){
  const errs=[];
  const m=path.basename(f).match(/^PAINEL-NORA(\d+)/i);
  const aq=/^PAINEL-NORAAQ\d+/i.test(path.basename(f));
  if((!aq&&(!m||Number(m[1])<92))||!P)return errs;
  (P.videos||[]).forEach(v=>{
    const t=v.movimentacao||'';const r=v.rotulo||'';
    const x=t.match(/\bpicks? up\b|holds? it (toward|at|up)|\bshows? it to the (lens|camera)\b|\btoss(es)?\b|\bthrows\b/i);
    if(x)errs.push(`regra 10.15: ${r} pede pegar e mostrar um objeto ("${x[0]}"): o Muse joga, dobra ou troca de mão`);
    if(/face up/i.test(t)&&/\bturns?\b[^;]*\bface up\b/i.test(t)&&!/while still holding it/.test(t))errs.push(`regra 10.15: ${r} vira uma carta sem o gesto à vista ("while still holding it")`);
    if(/while still holding it/.test(t)&&!/the scene holds only one \w+ card/.test(t))errs.push(`regra 10.15: ${r} vira uma carta sem dizer que só existe uma`);
    const z=t.replace(/without touching (it|them)/gi,'').match(/\btouch(es|ing)?\b[^;]{0,50}\b(statue|candle|vase|jar|pendulum|plate)\b/i);
    if(z)errs.push(`regra 10.15: ${r} toca num objeto ("${z[0]}"): o Muse lê o toque como pegar ou mexer; apontar sem tocar ("points toward … without touching it")`);
    if(/IMAGEM [23]/.test(v.primeiro_quadro||'')){
      const y=t.match(/\b(points? at|touch(es)?|lifts?|picks?)\b[^;]{0,60}\b(clock|phone|paper slip)\b/i);
      if(y)errs.push(`regra 10.15: ${r} começa na imagem B ou C e usa um objeto pequeno que a edição da imagem pode perder ("${y[0]}")`);
    }
  });
  return errs;
}

// 10/12/2026 (regra 10.16; o aluno: "ja anota nas regras, pra nao acontecer novamente"): a Nora em cima de um móvel. "Stands on the chair" pôs os pés
// na travessa de baixo (o hook do nora93). Todo prompt com alguém em pé, ajoelhado ou sentado em cima de um móvel diz a parte exata em que o pé ou o
// joelho fica (o assento, o tampo) e que nunca é a travessa ou o pé do móvel.
function regraCorpo(f,P){
  const errs=[];
  const m=path.basename(f).match(/^PAINEL-NORA(\d+)/i);
  const aq=/^PAINEL-NORAAQ\d+/i.test(path.basename(f));
  if((!aq&&(!m||Number(m[1])<93))||!P)return errs;
  const s=JSON.stringify(P);
  const re=/\b(stands?|standing|kneels?|kneeling|climbs?|climbing|steps?) (up )?on(to)? (the|a|top of the) [^;,."]{0,40}?\b(chair|stool|table|counter|bench|ladder|box|bed|dresser|cabinet)\b[^;"]{0,180}/gi;
  let x;
  while((x=re.exec(s))){
    if(/\b(floor|ground|rug|beside|next to|in front of|behind)\b/i.test(x[0].split(x[5])[0]))continue;
    if(!/\b(seat|tabletop|top surface|flat top|step of the ladder|mattress)\b/i.test(x[0])||!/\bnever on the (rungs?|crossbars?|legs?|frame)/i.test(x[0]))
      errs.push(`regra 10.16: "${x[0].slice(0,70)}…" não diz em que parte do móvel ficam os pés (o assento ou o tampo) nem "never on the rungs or crossbars"`);
  }
  return errs;
}

for(const f of process.argv.slice(2)){const pg=await b.newPage();const {P,erro}=lerPacote(f);const errs=erro?[erro]:[...regraColagens(P),...regraCopyIA(f,P),...regraMuse(f,P),...regraSuspiro(f,P),...regraMaos(f,P),...regraCorpo(f,P),...regraSonsMineracao(f,P),...regraSemData(f,P)];
pg.on('pageerror',e=>errs.push(e.message));pg.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await pg.goto('file://'+process.cwd()+'/'+f);await pg.waitForTimeout(200);console.log(f,'ERR:',errs.join('|')||'nenhum');await pg.close();}
await b.close();})();
