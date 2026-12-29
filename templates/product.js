'use strict';
// Preserve links shared before the research moved to a separate page.
function researchLink() {
  const anchors = ['#feelings','#overlap','#emotion','#design','#methods','#timing'];
  if (anchors.includes(location.hash)) location.replace('research.html'+location.hash);
}
researchLink();
window.addEventListener('hashchange', researchLink);
const concepts = {
  stylized:['TEST FIRST','Keep the details that matter',
    'A small, rounded figurine with a simplified body and an oversized head. Preserve the individual ear patch, white blaze and favorite pose. Test a removable base for private storage.',
    'Can owners recognize their own pet after the proportions change? Ask which details feel right and what they would change.',
    'Start here if it preserves recognition with fewer artist hours. The survey measured interest in likeness, leaving style preference open.','Stylized 3D figure of a corgi'],
  realistic:['COMPARE SIDE BY SIDE','Test what extra detail adds',
    'Use natural proportions, coat texture and finer markings. Compare it with the stylized proof of the same pet at the same scale.',
    'Does the owner recognize enough additional detail to choose this version at its full price? Record every revision and the time it takes.',
    'At CNY 100 per hour, two extra hours would require CNY 200 more per order to preserve unit contribution before commission.','Realistic miniature of the same corgi'],
  urn:['VALIDATE SEPARATELY','Keep ash storage optional',
    'Test an empty, personalized outer box sized to a provider’s sealed container. The design team would never receive ashes.',
    'Ask where owners keep the container, how discreet the design should be and whether they want a likeness on the lid at all.',
    'Of 66 respondents who wanted to retain ashes, 31 selected home storage and 19 selected making a keepsake. Eight chose both. A custom urn was never tested.','Personalized closed wooden corgi urn']
};
const screens = {
  start: {
    phase:'Care confirmed',title:'Your arrangements are complete.',
    copy:'If you wish, ask about a paw or nose print to keep. You can decide about a figure later or finish here. We won’t send reminders.',
    actions:[['finish','Finish here'],['imprint','Ask about an imprint'],['offer','Explore a figure']],
    why:'Separate the choices.',
    rationale:'Care, an imprint and a 3D order each need a separate decision. Declining a product never changes the arrangements or the timing of care.'
  },
  imprint:{
    phase:'Optional imprint',title:'You can keep the imprint yourself.',
    copy:'The provider would explain availability and price and ask permission first. You can take the imprint home. No order or digital copy is required.',
    actions:[['finish','Leave it there'],['offer','Explore a figure later']],
    why:'Let the owner keep control.',
    rationale:'An imprint may be time-sensitive. A model can wait. Any future use of an imprint on the base would need separate approval.'
  },
  offer:{
    phase:'Sample offer',title:'A figure based on your photos',
    copy:'Illustrative quote of CNY 1,280 for one stylized figure, a private preview, one revision and delivery. A partner would confirm the date before payment. You can stop here.',
    actions:[['brief','See a sample design brief'],['finish','Close']],
    why:'Show the commitment first.',
    rationale:'A visible price and scope help owners decide before sharing images. This pilot would start with one design only after testing both styles.'
  },
  brief:{
    phase:'Example brief',title:'What makes your pet recognizable?',
    copy:'For this corgi, keep the dark ear tip and the narrow white blaze. Use a seated pose and a green collar. In a real order, the artist would ask for 3 to 5 photos and agree on a deletion date.',
    actions:[['proof','Review the sample'],['finish','Pause']],
    why:'Make likeness specific.',
    rationale:'Two distinctive details give the artist and owner something concrete to review. Ask about hidden markings instead of inventing details.'
  },
  proof:{
    phase:'Sample proof',title:'Do the markings feel right?',
    copy:'Review the sample and choose how to proceed. A real proof would include front, side and back views, size and color references.',
    actions:[['approved','Approve the sample'],['revision','Request a change'],['finish','Leave on hold']],
    why:'Require explicit approval.',
    rationale:'The artist logs the approved version before production. An unanswered message never authorizes printing.'
  },
  revision:{
    phase:'Revision requested',title:'The print is on hold.',
    copy:'The artist would confirm the requested correction, send a new proof and wait for approval. One revision is included in this example.',
    actions:[['finish','Finish here']],
    why:'Track the cost of corrections.',
    rationale:'Record which feature failed, time spent and whether the next proof was accepted. Repeated errors in the same detail call for a better design brief.'
  },
  approved:{
    phase:'Example approval',title:'The next step would be printing.',
    copy:'The print partner would check the finished figure against your approved proof, package it discreetly and confirm delivery. This is the end of the simulation.',
    actions:[],why:'Close the loop on quality.',
    rationale:'Measure approval, reprints and delivered orders separately. The owner can report damage or a mismatch. Delete source files as agreed.'
  },
  finish:{
    phase:'Finished',title:'You’re all set.',
    copy:'No print has been ordered. Your care arrangements stay the same. You can decide later without follow-up messages.',
    actions:[],why:'Respect an exit.',
    rationale:'A person may value remembrance and still need distance. A clear ending is part of the service.'
  }
};
const el = id => document.getElementById(id);
function show(key, focus = true) {
  const page = screens[key];
  el('phase').textContent = page.phase;
  el('reason').textContent = page.why;
  el('rationale').textContent = page.rationale;
  const title = document.createElement('h3');
  title.textContent = page.title;
  title.tabIndex = -1;
  const body = document.createElement('p');
  body.textContent = page.copy;
  el('view').replaceChildren(title,body);
  if (key === 'proof') {
    const sample = document.createElement('div');
    sample.className='proof-example';
    sample.setAttribute('role','img');
    sample.setAttribute('aria-label','Illustrative front view of a stylized corgi figurine');
    el('view').insertBefore(sample,body);
  }
  el('choices').replaceChildren(...page.actions.map(([next, label]) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = label;
    button.dataset.path = next;
    button.addEventListener('click',()=>show(next));
    return button;
  }));
  el('screen').dataset.stage = key;
  if (focus) title.focus({preventScroll:true});
}
el('restart').addEventListener('click',()=>show('start'));
show('start',false);

const buttons=el('concept').querySelectorAll('button');
function compare(key) {
  const [priority,title,description,test,decision,label]=concepts[key];
  buttons.forEach(b=>b.setAttribute('aria-pressed',String(b.value===key)));
  el('object').dataset.kind=key;
  el('object').setAttribute('aria-label',label);
  el('priority').textContent=priority;
  el('concept-title').textContent=title;
  el('promise').textContent=description;
  el('test-concept').textContent=test;
  el('decision-concept').textContent=decision;
}
buttons.forEach(b=>b.addEventListener('click',()=>compare(b.value)));
compare('stylized');

const money=x=>(x<0?'−':'')+'CNY '+Math.abs(x).toLocaleString('en-US');
function model() {
  const hours=Number(el('hours').value), price=Number(el('test-price').value);
  const cost=300+hours*100, unit=price-cost, balance=unit*8-3000;
  el('hours-value').textContent=hours;
  el('price-value').textContent=money(price);
  el('break-even').innerHTML='<strong>'+money(balance)+'</strong><b>after setup at eight orders</b>';
  el('unit').textContent='Variable cost is '+money(cost)+' per sale. Each order contributes '+money(unit)+' before setup.';
  el('pilot-rule').textContent=unit<=0?'At this price each additional sale contributes zero or less. Rework the offer.':
   'It takes '+Math.ceil(3000/unit)+' orders to cover setup. At eight sales the minimum price is '+money(cost+375)+', before overhead and taxes.';
}
for (const key of ['hours','test-price']) el(key).addEventListener('input',model);
el('more').addEventListener('click',()=>{el('hours').value=7;model();});
el('restore-pilot').addEventListener('click',()=>{el('hours').value=5;el('test-price').value=1280;model();});
model();
