'use strict';
const byId = id => document.getElementById(id);
const {groups, labels, service, audit, portrait, ratings, actions, feelings, effects} = JSON.parse(byId('data').textContent);
const pct = (k, n) => (100*k/n).toFixed(1) + '%';
const rate = (k, n) => k + '/' + n + ' (' + pct(k, n) + ')';
const pp = x => (x > 0 ? '+' : '') + (100*x).toFixed(1);
const bars = rows => rows.map(([label, k, n]) =>
  '<div class="bar"><div>' + label + '<strong><span>' + k + '/' + n + '</span>' +
  pct(k,n) + '</strong></div><i><em style="width:' + pct(k,n) + '"></em></i></div>'
).join('');
let group = 'experienced', threshold = '4';


const feelingLabels = {sadness:'Overwhelming sadness', emptiness:'Prolonged emptiness', guilt:'Guilt',
  acceptance:'Calm acceptance', other:'Other'};
const outcomes = {memorial:'Want a keepsake', support:'Might seek support',
  avoid:'Might avoid reminders temporarily', ceremony:'See a ceremony as important'};

function renderFeelings(name) {
  const f = feelings, n = f.n;
  const multiple = f.core_count[2]+f.core_count[3];
  byId('multi').innerHTML = '<strong>' + pct(multiple, n) + '</strong><b>' +
    multiple + ' of ' + n + ' selected at least two</b>';
  byId('triple').textContent = f.core_count[3] + ' selected all three. The count shows how often feelings overlapped.';
  byId('felt').innerHTML = bars(Object.entries(feelingLabels).map(([k, label]) =>
    [label, f.selected[k], n]));
  const yes = f.selected[name], no = n-yes;
  const value = (k,m) => '<td>'+pct(k,m)+'<small>'+k+'/'+m+'</small></td>';
  const rows = Object.entries(outcomes).map(([key,label]) => {
    const [a,,b] = f.outcomes[name][key], [d, lo, hi] = effects[name][key];
    return '<tr><th scope="row">'+label+'</th>'+value(a,yes)+value(b,no)+'<td>'+pp(d)+
      '<small>('+pp(lo)+' to '+pp(hi)+')</small></td></tr>';
  });
  byId('cross').innerHTML = '<table aria-label="Preferences by '+feelingLabels[name]+'"><thead><tr><th scope="col">Preference</th>'+
    '<th scope="col">Selected</th><th scope="col">Unmarked</th><th scope="col">Gap (pp)</th>'+
    '</tr></thead><tbody>'+rows.join('')+'</tbody></table>';
  const key = {sadness:'memorial', emptiness:'avoid', guilt:'support'}[name];
  const k = f.outcomes[name][key][0];
  const intro = 'Of the ' + yes + ' people who selected ' + feelingLabels[name].toLowerCase() + ', ' + k;
  byId('cross-note').textContent = intro + {
    sadness:' wanted to keep something to remember their pet. The remaining ' + (yes-k) + ' did not give a definite yes. Offer a choice without assuming everyone wants a keepsake.',
    emptiness:' said they might temporarily avoid reminders. A useful interview question is when, if ever, they would like to see photos or receive a message.',
    guilt:' said they might seek support. The survey leaves open whom they would want to hear from and what kind of help they would welcome.'
  }[name];
}

byId('feel-select').querySelectorAll('button').forEach(button => button.addEventListener('click', () => {
  byId('feel-select').querySelectorAll('button').forEach(b =>
    b.setAttribute('aria-pressed',String(b===button)));
  renderFeelings(button.value);
}));
renderFeelings('sadness');

function renderOverlap() {
  const g = groups[group], n = g.n;
  const cells = g.joint[threshold], both = cells[0];
  const [lo, hi] = g.ci[threshold];
  const formal = both + cells[1], avoid = both + cells[2];
  const names = ['Both', 'Farewell only', 'Limit reminders only', 'Neither'];
  byId('subset').textContent = labels[group] + ' · n = ' + n + ' · ' +
      (threshold === '4' ? '4 or 5' : '5 only');
  byId('stat').innerHTML = '<strong>' + pct(both, n) + '</strong><b>' + both +
      ' rated both items highly</b>';
  byId('interval').textContent = '95% interval  ' + pct(lo, 1) + ' – ' + pct(hi, 1);
  byId('dots').style.gridTemplateColumns = 'repeat(' + (n > 150 ? 25 : 18) + ',1fr)';
  byId('dots').innerHTML = cells.map((k, i) => ('<i class="c' + i + '"></i>').repeat(k)).join('');
  byId('legend').innerHTML = cells.map((k, i) => '<div><i class="c' + i +
      '"></i>' + names[i] + '<b>' + k + '</b></div>').join('');
  byId('note').textContent = 'Among the ' + formal + ' who rated a formal farewell highly, ' +
    pct(both, formal) + ' also rated limiting reminders highly. Across this entire group, the share wanting fewer reminders was ' +
    pct(avoid, n) + '. People can want both. The overlap alone does not establish a link between the two preferences.';
}

function renderEmotion() {
  const g = groups[group], n = g.n;
  byId('scope').textContent = labels[group] + ' · n = ' + n + ' · High ratings are 4 or 5';
  byId('ratings').innerHTML = bars(Object.entries(ratings)
    .filter(([key]) => key !== 'consider_memorial_score')
    .map(([key, label]) => [label, g.ratings[key][0], n]));
  byId('actions').innerHTML = bars(Object.entries(actions)
    .map(([key, label]) => [label, g.actions[key], n]));
  byId('action-note').textContent = rate(g.keep_avoid[0], n) +
      ' said they might both keep something belonging to their pet and temporarily avoid reminders. The question asked what they might do in the future.';
  byId('empty').innerHTML = bars(g.empty_intent.map(([total, high], i) =>
      [['Rating 1–3', 'Rating 4', 'Rating 5'][i], high, total]));
  byId('sensitivity').innerHTML = g.contrasts.map(([d, lo, hi], i) =>
    '<div>' + ['Ratings 4–5 vs. 1–3', 'Rating 5 vs. 1–4'][i] +
    '<br><b>' + pp(d) + ' percentage points</b><br><span class="small">95% interval  ' +
    pp(lo) + ' to ' + pp(hi) + '</span></div>').join('');
  const [high, very] = g.ratings.consider_memorial_score;
  byId('intent-note').textContent = rate(g.memorial[0], n) + ' wanted a keepsake. In a separate question, ' +
    rate(high, n) + ' would consider a memorial suited to their needs. Only ' +
    rate(very, n) + ' chose “very likely.” The survey did not measure actual orders.';
}

function renderService() {
  const g = groups.all, n = g.n;
  const eligible = g.memorial[0] + g.memorial[1];
  const priced = service.price.reduce((a, b) => a+b);
  byId('ceremony').textContent = rate(g.ratings.loss_desire_proper_arrangement[0], n) +
    ' rated proper care for their pet’s remains highly. ' + g.ceremony[0] +
    ' considered a ceremony important, ' + g.ceremony[1] + ' said it depended on the situation and ' +
    g.ceremony[2] + ' felt no need for one. Of that last group, ' + service.private +
    ' preferred to cope privately.';
  byId('memento').textContent = 'Of the ' + eligible + ' respondents who wanted a keepsake or were undecided, ' +
    rate(service.resembles, eligible) + ' placed high importance on resemblance. Among those ' +
    service.resembles + ', ' + rate(service.custom.accept_photos_videos, service.resembles) +
    ' were receptive to providing photos or videos. Permission to send reminders needs a separate choice.';
  byId('cost').textContent = 'Of the ' + service.requirements_n + ' who answered the payment questions, ' +
    service.requirements.emotion + ' wanted the memorial to express their feelings and ' + service.requirements.relief +
    ' hoped it would ease the sense of loss. These are expectations. The budget question described an ideal memorial without specifying a product.';
  const ranges = ['Below CNY 500','CNY 2,000–5,000','CNY 5,000–10,000','CNY 10,000–30,000','CNY 30,000 or more'];
  byId('price').innerHTML = bars(service.price.map((k,i)=>[ranges[i],k,priced]));
  byId('price-note').textContent = 'The '+(n-priced)+' respondents who were unlikely to consider a memorial had no recorded budget. No CNY 500–2,000 band appears in the export. We cannot tell whether it was offered.';
  byId('audit').textContent = 'The survey ran from '+audit.start+' to '+audit.end+'. Median age was '+
    audit.age_median+'. There were '+audit.duplicates+' duplicate rows across the selected fields after excluding timestamps. Follow-up questions use their own denominators.';
  const tested = audit.sensitivity;
  byId('flagged').textContent = 'Among the '+groups.other.n+' reporting no prior loss, '+(n-tested.n)+
    ' also reported paying for a pet funeral or cremation, or struggling with a loss for months. With these responses excluded, the share rating both farewell and limiting reminders 4 or 5 changes from '+
    pct(g.joint['4'][0],n)+' to '+pct(tested.both,tested.n)+'. This check does not affect the recalled feelings in section 01.';
}

for (const id of ['cohorts', 'thresholds']) {
  const buttons = byId(id).querySelectorAll('button');
  buttons.forEach(button => button.addEventListener('click', () => {
    buttons.forEach(other => other.setAttribute('aria-pressed', String(other === button)));
    if (id === 'cohorts') {
      group = button.value;
      renderEmotion();
    } else {
      threshold = button.value;
    }
    renderOverlap();
  }));
}
renderOverlap();
renderEmotion();
renderService();

function renderPilot() {
  const full = groups.all, k = portrait.all_three;
  byId('portrait-fit').innerHTML = bars([
    ['Want a keepsake', full.memorial[0], full.n],
    ['Also value resemblance', portrait.wants_and_likeness, full.n],
    ['Also open to sharing images', k, full.n]
  ]);
  byId('portrait-detail').textContent = 'Among those ' + k + ', ' + portrait.wait +
    ' were open to a two-to-eight-week wait. ' + portrait.very_likely +
    ' were very likely to consider an ideal memorial. No one was shown a portrait.';
  byId('portrait-budget').textContent = 'Of the ' + portrait.priced +
    ' people meeting all three criteria who gave a budget, ' + portrait.budget_2k_5k +
    ' selected CNY 2,000–5,000 for an ideal memorial. The proposed portrait price tests the gap in the recorded bands. It needs a real sales test.';
}

const controls = ['price', 'variable', 'setup', 'orders'];
const format = value => value.toLocaleString('en-US');
function calculatePilot() {
  const [price, variable, setup, orders] = controls.map(id => {
    const value = byId(id+'-test').valueAsNumber;
    byId(id+'-value').textContent = format(value);
    return value;
  });
  const unit = price - variable;
  const balance = orders * unit - setup;
  const minimum = unit > 0 ? Math.ceil(setup / unit) : Infinity;
  byId('break-even').innerHTML = unit > 0
    ? '<strong>'+format(minimum)+'</strong><b>orders to cover setup</b>'
    : '<strong>No break-even</strong><b>Each sale contributes zero or less.</b>';
  byId('unit').textContent = 'Contribution per order is CNY '+format(unit)+' ('+pct(unit,price)+').';
  byId('balance').textContent = 'With '+orders+' paid '+(orders===1?'order':'orders')+
    ' from 40 quotes ('+pct(orders,40)+'), the balance after setup is CNY '+format(balance)+'.';
  let rule;
  if (minimum > 40) rule = 'The current price and costs cannot cover setup within 40 quotes. Change the offer before launching.';
  else if (orders < 5) rule = 'Pause expansion and review demand before spending more.';
  else if (orders < 8 || balance < 0) rule = 'Review the offer. Expansion requires at least eight completed orders and recovery of setup costs.';
  else rule = 'The volume and cost targets are met in this scenario. Check actual on-time delivery and consent before expanding.';
  byId('pilot-rule').textContent = rule;
}
for (const id of controls) byId(id+'-test').addEventListener('input', calculatePilot);
byId('restore-pilot').addEventListener('click', () => {
  for (const id of controls) {
    const input = byId(id+'-test');
    input.value = input.defaultValue;
  }
  calculatePilot();
});
renderPilot();
calculatePilot();
