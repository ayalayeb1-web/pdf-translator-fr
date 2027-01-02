const{chromium,devices}=require('playwright'),http=require('http'),fs=require('fs'),assert=require('assert');
// node deutsch/test.js : parcourt l'application dans un iPhone simulé (Playwright). Captures dans $TMPDIR/deutsch-test.
const R=__dirname;const T=require('os').tmpdir()+'/deutsch-test';fs.mkdirSync(T+'/shots',{recursive:true});process.chdir(T);
(async()=>{
 const srv=http.createServer((q,r)=>{const f=R+(q.url.split('?')[0]==='/'?'/index.html':q.url.split('?')[0]);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('.js')?'text/javascript':f.endsWith('.png')?'image/png':'text/html'});r.end(fs.readFileSync(f))}).listen(8123);
 const U='http://localhost:8123/',b=await chromium.launch(),errs=[];
 const dev={...devices['iPhone 13'],defaultBrowserType:undefined,deviceScaleFactor:1};
 const tel=async()=>{const c=await b.newContext({...dev,acceptDownloads:true});await c.addInitScript(()=>{navigator.canShare=undefined;window.__dit=[];speechSynthesis.speak=u=>window.__dit.push([u.text,u.rate])});const p=await c.newPage();p.setDefaultTimeout(5000);p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('dialog',d=>d.accept());await p.goto(U);return[c,p]};
 const[c1,p]=await tel();
 await p.screenshot({path:'shots/1.png'});
 // SM-2 : valeurs de référence
 const r=await p.evaluate(()=>{let c,o=[];for(const q of[4,4,4,4,1,4]){c=sm2(c,q,0);o.push([c.rep,c.int,+c.ef.toFixed(2)])}return o});
 assert.deepEqual(r,[[1,1,2.5],[2,6,2.5],[3,15,2.5],[4,38,2.5],[0,1,1.96],[1,1,1.96]]);
 assert.deepEqual(await p.evaluate(()=>[MOTS.length,THEMES.length,ERREURS]),[1262,48,[]]);
 // chaque verbe de la liste montre son passé ; les mots A1 passent avant les mots A2
 assert.deepEqual(await p.evaluate(()=>{const n=MOTS.filter(m=>!moduleDe(m)).map(m=>m.niveau);return[plHtml(MOTS.find(m=>m.de==='umziehen')).includes('ist umgezogen'),n.lastIndexOf('A1')<n.indexOf('A2')]}),[true,true]);
 // retard étalé et série
 const k=await p.evaluate(()=>{const p=neufProfil('',''),a=jour();MOTS.slice(0,200).forEach((m,i)=>p.cartes[m.id]={ef:2.5,rep:1,int:1,oublis:0,du:a-i%9});const c=composer(p,30,MOTS,a);p.jours[a-1]={seances:1};p.jours[a-2]={seances:1};return[c.rev.length,c.neufs.length,c.reste,serie(p,a)]});
 assert.deepEqual(k,[45,0,155,2]);
 await p.click('text=Pharmacienne, microbiologie');await p.screenshot({path:'shots/2.png',fullPage:true});
 await p.click('[data-duree="15"]');await p.click('text=Commencer la séance');await p.screenshot({path:'shots/3.png'});
 let n=0,art=0,seen={};
 while(!(await p.$('text=Gut gemacht!'))&&n++<80){
  if(await p.$('[data-suite]')){const t=(await p.$('text=J’ai répété'))?'oral':'neuf';if(!seen[t]){seen[t]=1;await p.screenshot({path:`shots/4-${t}.png`})}await p.click('[data-suite]');continue}
  if(await p.$('[data-art]')){if(!art++)await p.screenshot({path:'shots/5-question.png'});await p.click('[data-art=die]')}
  else if(await p.$('[data-voir]'))await p.click('[data-voir]');
  if(await p.$('.faux')&&!seen.f){seen.f=1;await p.screenshot({path:'shots/6-faux.png'})}
  if(await p.$('[data-bis]')){await p.click('[data-bis="1"]');continue}
  await p.click(n===12?'[data-note="1"]':(await p.$('[data-note="4"]:not([disabled])'))?'[data-note="4"]':'[data-note="3"]');
 }
 await p.screenshot({path:'shots/7-fin.png'});assert(n<80);
 await p.click('text=Revenir à l’accueil');
 let d=await p.evaluate(()=>JSON.parse(localStorage['deutsch.v1']));assert.equal(Object.keys(d.profils.elle.cartes).length,5);assert.equal(Object.values(d.profils.elle.jours)[0].seances,1);
 assert((await p.evaluate(()=>__dit.length))>0);
 // un nom avec article, jour suivant, et FR→DE
 await p.evaluate(()=>{const a=jour(),p=P();MOTS.filter(m=>m.theme==='apotheke').forEach((m,i)=>p.cartes[m.id]={ef:2.5,rep:i%2?2:1,int:6,oublis:i%4,du:a});MOTS.filter(m=>!m.art||m.theme!=='apotheke').forEach(m=>{if(p.cartes[m.id])p.cartes[m.id].du=a+5});garde();affiche()});
 await p.click('text=Commencer la séance');let F=0;
 for(let i=0;i<15&&!(await p.$('[data-suite]'));i++){if(await p.$('text=Dites-le en allemand, avec l’article')){if(!F++)await p.screenshot({path:'shots/8-fr.png'});await p.click('[data-voir]')}else{if(!seen.q){seen.q=1;await p.screenshot({path:'shots/5-question.png'})}await p.click('[data-art=das]');if(await p.$('.faux')&&!seen.g){seen.g=1;await p.screenshot({path:'shots/6-faux.png'})}}await p.click('[data-note="3"]')}
 assert(F>0);await p.click('[aria-label="Arrêter la séance"]');
 await p.click('[data-onglet=mots]');await p.click('summary >> nth=1');await p.screenshot({path:'shots/9-mots.png'});
 await p.fill('#q','apoth');assert.equal(await p.locator('#liste .mot').count(),3);assert.equal(await p.evaluate(()=>document.activeElement.id),'q');
 await p.click('[data-onglet=nous]');await p.fill('#nom','<b>A</b>');await p.press('#nom','Tab');
 await p.screenshot({path:'shots/10-nous.png',fullPage:true});
 const[dl]=await Promise.all([p.waitForEvent('download'),p.click('text=Exporter >> nth=-1')]);await dl.saveAs('exp.json');
 // deuxième téléphone
 const[c2,q]=await tel();await q.click('text=Pharmacien d’officine');await q.click('[data-onglet=nous]');
 for(const[t,m]of[['{oups','lisible'],['{"format":"deutsch","profils":{"elle":{}}}','pas une sauvegarde']]){fs.writeFileSync('bad.json',t);await q.setInputFiles('#fichier','bad.json');await q.waitForFunction(m=>document.querySelector('#dit').textContent.includes(m),m)}
 await q.setInputFiles('#fichier','exp.json');await q.waitForSelector('text=Importer les profils cochés');await q.screenshot({path:'shots/11-import.png'});
 assert.deepEqual(await q.$$eval('[data-imp]:checked',e=>e.map(x=>x.dataset.imp)),['elle']);
 await q.click('[data-confirmer]');d=await q.evaluate(()=>[D.actif,Object.keys(D.profils.elle.cartes).length,Object.keys(D.profils.lui.cartes).length,document.querySelectorAll('h2 b').length]);assert.deepEqual(d,['lui',20,0,0]);
 await q.click('[data-annuler]');assert.equal(await q.evaluate(()=>Object.keys(D.profils.elle.cartes).length),0);
 // contenu ajouté : mauvais puis bon
 const w={id:'x1',de:'Zelle',art:'die',pl:'Zellen',fr:'la cellule',ex:'Die Zelle ist klein.',exFr:'La cellule est petite.',theme:'apotheke'};
 fs.writeFileSync('w.json',JSON.stringify([{...w,art:'dre'}]));await q.setInputFiles('#fichier','w.json');await q.waitForTimeout(200);assert.equal(await q.evaluate(()=>MOTS.length),1262);
 fs.writeFileSync('w.json',JSON.stringify([w]));await q.setInputFiles('#fichier','w.json');await q.waitForFunction(()=>MOTS.length===1263);
 // hors ligne, serveur éteint
 await q.evaluate(()=>navigator.serviceWorker.ready);srv.close();srv.closeAllConnections();await c2.setOffline(true);await q.reload();await q.waitForSelector('text=Combien de temps');assert.equal(await q.evaluate(()=>MOTS.length),1263);
 // clair, petit écran, débordement
 await q.setViewportSize({width:320,height:568});await q.evaluate(()=>{D.reglages.mode='clair';affiche()});await q.screenshot({path:'shots/12-clair320.png',fullPage:true});
 for(const o of['jour','mots','nous']){await q.click(`[data-onglet=${o}]`);assert(await q.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),o)}
 assert.deepEqual(errs.filter(e=>!/ERR_|Failed to load/.test(e)),[]);console.log('OK');await b.close();process.exit(0)
})().catch(e=>{console.error(e);process.exit(1)});
