'use strict';
// Preserve links shared before the research moved to a separate page.
function researchLink() {
  const anchors = ['#feelings','#overlap','#emotion','#design','#methods','#timing'];
  if (anchors.includes(location.hash)) location.replace('research.html'+location.hash);
}
researchLink();
window.addEventListener('hashchange', researchLink);
const screens = {
  start: {
    phase:'Care confirmed', title:'Your arrangements are complete.',
    copy:'There is nothing else you need to do. If you ever want a keepsake, you can take a card home or see the details now.',
    actions:[['finish','Finish here'], ['later','Take a card for later'], ['offer','See the portrait now']],
    why:'Make it easy to leave.',
    rationale:'Care is complete before a paid option appears. The owner can leave without giving a reason, uploading a photo or choosing a ceremony.'
  },
  finish: {
    phase:'Finished', title:'You’re all set.',
    copy:'Your care arrangements stay the same. We won’t send you any keepsake messages.',
    actions:[],
    why:'A clear ending is a good outcome.',
    rationale:'Choosing to stop closes the offer. Staff should never reopen it to improve a sales target. I’d check whether owners can leave without feeling pressured.'
  },
  later: {
    phase:'Take-home card', title:'For whenever you’re ready',
    copy:'This card opens a private information page. It carries no name or pet photo. You can use it whenever you like, or discard it.',
    actions:[['offer','Open the card later'],['finish','Leave it here']],
    why:'Give the owner control over contact.',
    rationale:'A printed link needs no account or phone number. This simulates returning on another day. A usability test would check whether people can still find the card a week later.'
  },
  offer: {
    phase:'Optional keepsake', title:'A framed portrait from your photos',
    copy:'CNY 1,280 including delivery. One A4 portrait from 3–5 photos, a private preview and one revision. Delivery within four weeks. No ceremony booking required.',
    actions:[['quote','Check the next steps'], ['finish','Close without ordering']],
    why:'Show the full commitment first.',
    rationale:'The same offer works on the day or later. Owners can check the price and timing before sharing images. If many return but stop here, I’d ask whether price, format or timing is the barrier.'
  },
  quote: {
    phase:'Before a quote', title:'You choose what to share.',
    copy:'For a real order, the artist would confirm the price and agree on a photo deletion date with you. You would approve a private preview before printing. No order has been placed.',
    actions:[['offer','Back to the offer'], ['finish','Finish here']],
    why:'Keep a quote separate from a sale.',
    rationale:'The prototype ends before any personal data is requested. In a pilot, I’d count a voluntary quote, payment and completed delivery separately. No sales follow-up would be automatic.'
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

const liftButtons = el('lift').querySelectorAll('button');
function modelCard(extra) {
  const net = extra * 96 - 100;
  liftButtons.forEach(b => b.setAttribute('aria-pressed',String(Number(b.value) === extra)));
  const summary = net < 0 ? 'Printing costs exceed the expected contribution. Keep the sheet alone.'
    : 'This covers printing. Check staff time and whether the increase holds across both providers.';
  el('increment').innerHTML = '<strong>'+(net < 0 ? '−' : '+')+'CNY '+Math.abs(net)+'</strong> per 100 visits. '+summary;
}
liftButtons.forEach(b=>b.addEventListener('click',()=>modelCard(Number(b.value))));
modelCard(2);
