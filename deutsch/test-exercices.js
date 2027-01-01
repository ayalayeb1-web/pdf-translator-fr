const{chromium,devices}=require('playwright'),http=require('http'),fs=require('fs'),assert=require('assert');
// node deutsch/test.js : parcourt l'application dans un iPhone simulé (Playwright). Captures dans $TMPDIR/deutsch-test.
const R=__dirname;const T=require('os').tmpdir()+'/deutsch-test';fs.mkdirSync(T+'/shots',{recursive:true});process.chdir(T);
(async()=>{
 const srv=http.createServer((q,r)=>{const f=R+(q.url.split('?')[0]==='/'?'/index.html':q.url.split('?')[0]);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('.js')?'text/javascript':f.endsWith('.png')?'image/png':'text/html'});r.end(fs.readFileSync(f))}).listen(8124);
 const U='http://localhost:8124/',b=await chromium.launch(),errs=[];
 const dev={...devices['iPhone 13'],defaultBrowserType:undefined,deviceScaleFactor:1};
 const tel=async()=>{const c=await b.newContext({...dev,acceptDownloads:true});await c.addInitScript(()=>{navigator.canShare=undefined;window.__dit=[];speechSynthesis.speak=u=>window.__dit.push([u.text,u.rate])});const p=await c.newPage();p.setDefaultTimeout(5000);p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('dialog',d=>d.accept());await p.goto(U);return[c,p]};
 const[c,p]=await tel();
 // correction des réponses
 const g=await p.evaluate(()=>{const j=(a,...r)=>{const x=juge(a,r);return[x.ok,!!x.note]};return{
  exact:j('ich bin apothekerin','Ich bin Apothekerin'),parfait:j('Ich bin Apothekerin.','Ich bin Apothekerin'),tre:j('Ich moechte zahlen','Ich möchte zahlen'),sans:j('Ich mochte zahlen','Ich möchte zahlen'),
  ordre:j('Heute ich lerne Deutsch','Heute lerne ich Deutsch'),faux:j('Ich habe ein Termin','Ich brauche einen Termin'),schon:j('schon','schön'),m:manque('Ich brauche einen Termin','Ich brauche ein Termin').filter(x=>!x[1]).map(x=>x[0]),
  ph:phraseDe({question:'Ich ___ jeden Tag Deutsch. (lernen)'},'lerne')}});
 assert.deepEqual(g,{exact:[true,true],parfait:[true,false],tre:[true,true],sans:[false,true],ordre:[false,true],faux:[false,false],schon:[false,true],m:['einen'],ph:'Ich lerne jeden Tag Deutsch.'});
 assert.deepEqual(await p.evaluate(()=>[LECONS.length,LECONS.flatMap(l=>l.exercices).length,DIALOGUES.length,ERREURS]),[20,177,6,[]]);
 // chaque bonne réponse est acceptée, chaque mauvais choix refusé
 assert.deepEqual(await p.evaluate(()=>LECONS.flatMap(l=>l.exercices).filter(e=>!solution(e).every(r=>juge(r,solution(e)).ok)||e.type==='qcm'&&e.autres.some(a=>juge(a,[e.reponse]).ok&&a.toLowerCase()!==e.reponse.toLowerCase())).map(e=>e.id)),[]);
 // une sauvegarde de l'étape 1 (sans leçons) s'ouvre toujours
 await p.evaluate(()=>localStorage.setItem('deutsch.v1',JSON.stringify({v:1,actif:'elle',profils:{elle:{nom:'Amina',but:'B1',cartes:{'a1-saluer-01':{ef:2.5,rep:1,int:1,oublis:0,du:1}},jours:{},hebdo:180,duree:30,maj:5},lui:{nom:'',but:'B2',cartes:{},jours:{},hebdo:180,duree:30,maj:0}},ajouts:[],reglages:{mode:'sombre',voix:'',vitesse:1},exporte:0})));
 await p.reload();await p.waitForSelector('text=Leçon : Se présenter');await p.screenshot({path:'shots/20-jour.png',fullPage:true});
 // toutes les leçons : tableau lisible, pas de débordement
 await p.click('[data-onglet=lecons]');await p.screenshot({path:'shots/21-lecons.png'});
 for(const id of await p.$$eval('[data-lecon]',b=>b.map(x=>x.dataset.lecon))){await p.click(`[data-lecon="${id}"]`);assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),id);if(id==='a1-akkusativ'||id==='a1-modaux')await p.screenshot({path:`shots/22-${id}.png`,fullPage:true});await p.click('[aria-label="Arrêter la séance"]')}
 // une leçon entière ; la première fois, les 2 premières réponses sont fausses
 await p.click('[data-lecon="a1-v2"]');await p.click('[data-suite]');let vus={},n=0,f=0;
 while(!(await p.$('text=Gut gemacht!'))&&n++<40){
  const e=await p.evaluate(()=>({...S.file[S.i].e,bis:S.file[S.i].bis,ch:S.file[S.i].ch}));const faux=!e.bis&&f<3&&(e.type==='qcm'&&!vus.qcm||e.type==='ordre'&&!vus.ordre||e.type==='trou'&&!vus.trou);if(faux)f++;
  if(!vus[e.type])await p.screenshot({path:`shots/23-${e.type}.png`});
  if(e.type==='qcm')await p.click(`[data-choix="${e.ch.findIndex(c=>(c===e.reponse)!==faux)}"]`);
  else if(e.type==='ordre'){const ord=await p.evaluate(()=>{const e=S.file[S.i].e,r=net(e.reponses[0]).toLowerCase().split(' '),u=[];for(const w of r)u.push(e.mots.findIndex((m,i)=>!u.includes(i)&&net(m).toLowerCase()===w));return u});if(faux)ord.reverse();for(const i of ord)await p.click(`[data-pose="${i}"]`);await p.click('[data-verifie]')}
  else{await p.fill('#saisie',faux?'falsch':(e.reponses||[e.phrase])[0]);await p.press('#saisie','Enter')}
  await p.waitForSelector('.res');assert.equal(!!(await p.$('.res.non')),faux,e.id);
  if(!vus[e.type])await p.screenshot({path:`shots/24-${e.type}-res.png`});vus[e.type]=1;await p.click('#suite');
 }
 assert.equal(Object.keys(vus).length,5);
 let d=await p.evaluate(()=>[D.profils.elle.lecons['a1-v2'],Object.keys(D.profils.elle.exos).length,D.profils.elle.jours[jour()].seances]);assert.deepEqual([d[0].juste,d[0].total,d[1],d[2]],[5,8,8,1]);
 // touches ä ö ü ß, et réponse vide refusée
 await p.click('[data-fermer]');await p.click('[data-onglet=lecons]');await p.click('[data-lecon="a1-modaux"]');await p.evaluate(()=>{S.i=S.file.findIndex(x=>x.e&&x.e.type==='trou');affiche()});await p.click('[data-lettre="ö"]');assert.equal(await p.inputValue('#saisie'),'ö');await p.fill('#saisie',' ');await p.press('#saisie','Enter');assert(!(await p.$('.res')));await p.click('[aria-label="Arrêter la séance"]');
 // les fautes de grammaire reviennent ; pas de nouvelle leçon avant 3 jours
 d=await p.evaluate(()=>{const a=jour(),c=composer(P(),30,MOTS,a+1,LECONS),e=composer(P(),30,MOTS,a+3,LECONS);return[c.exos.length,c.lecon,e.lecon&&e.lecon.id,composer(P(),15,MOTS,a+3,LECONS).lecon]});assert.deepEqual(d,[8,null,'a1-sein',null]);
 // à deux
 await p.click('[data-onglet=nous]');await p.screenshot({path:'shots/25-nous.png',fullPage:true});await p.click('text=Séance à deux');vus={};n=0;
 while(!(await p.$('text=Gut gemacht!'))&&n++<80){const t=await p.evaluate(()=>S.file[S.i].t);if(!vus[t]){vus[t]=1;if(t==='dialogue')assert(await p.$('text=joue'));await p.screenshot({path:`shots/26-${t}.png`,fullPage:true})}
  if(t==='duo')await p.click('[data-voir]');if(t==='duel')await p.click(`[data-duelrep="${await p.evaluate(()=>{const x=S.file[S.i];return x.qui==='elle'?x.ch.indexOf(x.bon):x.ch.findIndex(c=>c!==x.bon)})}"]`);await p.click('[data-suite]')}
 await p.screenshot({path:'shots/27-fin.png'});d=await p.evaluate(()=>[D.duels.length,D.duels[0].elle,D.duels[0].lui,Object.keys(D.profils.lui.jours).length,D.profils.lui.maj]);assert.deepEqual(d,[1,6,0,0,0]);
 // vendredi et échange des duels sans doublon
 await p.click('[data-fermer]');const[dl]=await Promise.all([p.waitForEvent('download'),(async()=>{await p.click('[data-onglet=nous]');await p.click('[data-exporter]')})()]);await dl.saveAs('e2.json');
 const[c2,q]=await tel();await q.click('text=Pharmacien d’officine');await q.evaluate(()=>{const g=Date.prototype.getDay;Date.prototype.getDay=()=>5;affiche();Date.prototype.getDay=g});await q.screenshot({path:'shots/28-vendredi.png',fullPage:true});await q.click('[data-duofait]');assert.equal(await q.evaluate(()=>serie(P())),1);
 for(let i=0;i<2;i++){await q.click('[data-onglet=nous]');await q.setInputFiles('#fichier','e2.json');await q.click('[data-confirmer]')}
 assert.deepEqual(await q.evaluate(()=>[D.duels.length,D.profils.elle.lecons['a1-v2'].juste,D.actif]),[1,5,'lui']);
 // leçon ajoutée : mauvaise puis bonne
 const l={id:'x',niveau:'A2',titre:'Essai',but:'b',texte:[{p:'x'}],exercices:[{id:'x-1',type:'trou',question:'Ich bin.',reponses:['a']}]};
 fs.writeFileSync('l.json',JSON.stringify([l]));await q.setInputFiles('#fichier','l.json');await q.waitForTimeout(200);assert.equal(await q.evaluate(()=>LECONS.length),20);
 l.exercices[0].question='Ich ___ da.';fs.writeFileSync('l.json',JSON.stringify([l]));await q.setInputFiles('#fichier','l.json');await q.waitForFunction(()=>LECONS.length===21);
 // reconnaissance vocale simulée
 await q.evaluate(()=>{D.reglages.micro=true;lancer([{t:'oral',m:MOTS[0]}]);affiche()});if(await q.$('[data-micro]')){await q.evaluate(()=>{S.ent='hallo ich bin';affiche()});await q.screenshot({path:'shots/29-micro.png'})}else console.log('pas de reconnaissance vocale ici');
 assert.deepEqual(errs.filter(e=>!/ERR_|Failed to load/.test(e)),[]);console.log('OK');await b.close();process.exit(0)
})().catch(e=>{console.error(e);process.exit(1)});
