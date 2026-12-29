"""All estimates can be recomputed from published counts with the Python standard library."""
from math import hypot, sqrt
from statistics import NormalDist

Z = NormalDist().inv_cdf(0.975)

RATINGS = {
    'attachment_diff_without': 'Hard to imagine life without them',
    'attachment_strong_emptiness': 'Expect a strong sense of emptiness',
    'recovery_long_time': 'Expect a long recovery',
    'loss_desire_presence': 'Want their presence in some form',
    'loss_desire_proper_arrangement': 'Want proper care for their remains',
    'loss_desire_formal_goodbye': 'Want a formal goodbye',
    'loss_avoid_reminders': 'Prefer to limit ongoing reminders',
    'consider_memorial_score': 'Would consider a fitting memorial',
}
ACTIONS = {
    'act_keep_mementos': 'Keep fur or belongings',
    'act_seek_support': 'Seek support from others',
    'act_active_memorial': 'Look for ways to remember',
    'act_ceremony_farewell': 'Say goodbye with a ritual',
    'act_avoid_reminders': 'Avoid reminders for a while',
    'act_symbolic_meaning': 'Find a symbolic keepsake',
}
GROUPS = {'experienced': 'Prior loss', 'other': 'No prior loss', 'all': 'All respondents'}
FORMAL, AVOID = 'loss_desire_formal_goodbye', 'loss_avoid_reminders'
SCORE = 'consider_memorial_score'


def wilson(k, n):
    """95% score interval for a proportion, including boundary values."""
    if not 0 <= k <= n or n <= 0:
        raise ValueError(f'Invalid numerator/denominator: {k}/{n}')
    p = k / n
    center = (p + Z**2 / (2*n)) / (1 + Z**2 / n)
    half = Z * sqrt(p * (1-p) / n + Z**2 / (4*n*n)) / (1 + Z**2 / n)
    return max(0.0, center-half), min(1.0, center+half)


def difference(a, b):
    """Difference of two independent rates, Newcombe hybrid score interval."""
    la, ua = wilson(*a)
    lb, ub = wilson(*b)
    pa, pb = a[0]/a[1], b[0]/b[1]
    d = pa - pb
    return d, d - hypot(pa-la, ub-pb), d + hypot(ua-pa, pb-lb)


def combine(a, b):
    """Sum only disjoint count tables. Non-additive summaries are excluded."""
    if isinstance(a, dict):
        if a.keys() != b.keys():
            raise ValueError('Group schemas differ')
        return {k: combine(a[k], b[k]) for k in a if k != 'age_median'}
    if isinstance(a, list):
        return [combine(i, j) for i, j in zip(a, b, strict=True)]
    return a + b


def groups(data):
    all_rows = combine(data['experienced'], data['other'])
    all_rows['age_median'] = data['audit']['age_median']
    return {k: data[k] if k != 'all' else all_rows for k in GROUPS}


def contrast(g, cutoff=4, outcome=4):
    """High vs remaining emptiness ratings; choose a separate outcome cut-off."""
    split = {4: 1, 5: 2}[cutoff]
    rows = g['empty_intent']
    def pair(subset):
        return sum(row[outcome-3] for row in subset), sum(row[0] for row in subset)
    return pair(rows[split:]), pair(rows[:split])


def check(data):
    """Verify marginals, branch sizes and monotonic thresholds before rendering."""
    def ensure(ok, field):
        if not ok:
            raise ValueError(f'Inconsistent count table: {field}')
    ensure(data['schema'] == 4, 'schema')
    cohorts = groups(data)
    for name, g in {**cohorts, 'sensitivity': data['audit']['sensitivity']}.items():
        table = g['ceremony_keepsake']
        ensure(len(table) == 3 and all(len(r) == 3 and min(r) >= 0 for r in table),
               name + ' choice counts')
        ensure(list(map(sum, table)) == g['ceremony'] and sum(g['ceremony']) == g['n'],
               name + ' ceremony margin')
        columns = list(map(sum, zip(*table)))
        timing = g['time_to_decide']
        ensure(len(timing) == 2 and all(0 <= k <= n for k,n in zip(timing, columns)),
               name + ' keepsake timing')
        if name != 'sensitivity':
            ensure(0 <= g['actions']['act_avoid_reminders']-sum(timing) <= columns[2],
                   name + ' timing margin')
        m = g['memorial']
        if name == 'sensitivity':
            ensure(columns[0] == m, name + ' keepsake margin')
        else:
            ensure(columns == [m[0], m[1], sum(m[2:])], name + ' keepsake margin')
    for name, g in cohorts.items():
        n = g['n']
        ensure(set(g['ratings']) == set(RATINGS), 'ratings')
        ensure(set(g['actions']) == set(ACTIONS), 'actions')
        ensure(sum(g['ceremony']) == n and sum(g['ceremony'][:2]) == g['branch'], 'branch')
        ensure(sum(g['memorial']) == n and min(g['memorial']) >= 0, 'memorial')
        ensure(all(0 <= b <= a <= n for a, b in g['ratings'].values()), 'thresholds')
        ensure(all(0 <= x <= n for x in g['actions'].values()), 'actions')
        ensure(0 <= g['help'][1] <= g['help'][0] <= g['branch'] <= n, 'ceremony')
        for idx, key in enumerate(('4', '5')):
            x = g['joint'][key]
            ensure(min(x) >= 0 and sum(x) == n, name + ' joint')
            ensure(x[0]+x[1] == g['ratings'][FORMAL][idx], 'formal')
            ensure(x[0]+x[2] == g['ratings'][AVOID][idx], 'avoid')
        ensure(g['joint']['5'][0] <= g['joint']['4'][0], 'joint thresholds')
        y = g['keep_avoid']
        ensure(min(y) >= 0 and sum(y) == n, 'coping')
        ensure(y[0]+y[1] == g['actions']['act_keep_mementos'], 'keep')
        ensure(y[0]+y[2] == g['actions']['act_avoid_reminders'], 'avoid action')
        rows = g['empty_intent']
        ensure(all(0 <= b <= a <= m for m, a, b in rows), 'empty_intent')
        ensure([sum(x) for x in zip(*rows)] == [n, *g['ratings'][SCORE]], 'score')
        ensure([n-rows[0][0], rows[2][0]] == g['ratings']['attachment_strong_emptiness'],
               'emptiness')
    g, service = cohorts['all'], data['service']
    ensure(g['n'] == data['audit']['n'], 'sample')
    ensure(0 <= service['private'] <= g['n'] - g['branch'], 'private coping')
    ensure(0 < service['resembles'] <= sum(g['memorial'][:2]), 'memento branch')
    ensure(all(0 <= x <= service['resembles'] for x in service['custom'].values()), 'custom')
    ensure(all(0 <= k <= service['requirements_n'] for k in service['requirements'].values()), 'req')
    ensure(sum(service['price']) == service['requirements_n'] == sum(service['intent'][2:]), 'price base')
    ensure([sum(r) for r in service['types']] == g['ceremony'][:2], 'ceremony types')
    ensure(sum(service['intent']) == g['n'], 'intent')
    f, exp = data['feelings'], cohorts['experienced']
    ensure(f['n'] == exp['n'] == sum(f['core_count']), 'emotion base')
    ensure(sum(f['selected'][k] for k in f['outcomes']) == sum(i*c for i,c in enumerate(f['core_count'])),
           'co-selected items')
    ensure(sum(f['pairs'].values()) == f['core_count'][2] + 3*f['core_count'][3], 'pairs')
    targets = dict(memorial=exp['memorial'][0], support=exp['actions']['act_seek_support'],
                   avoid=exp['actions']['act_avoid_reminders'], ceremony=exp['ceremony'][0])
    for key, outcomes in f['outcomes'].items():
        ensure(outcomes.keys() == targets.keys(), 'emotion outcomes')
        for metric, x in outcomes.items():
            ensure(min(x) >= 0 and sum(x) == f['n'] and x[0]+x[1] == f['selected'][key]
                   and x[0]+x[2] == targets[metric], f'{key}/{metric}')
    flags = data['audit']['flagged']
    ensure(sum(flags) == cohorts['other']['n'] and flags[-1]+exp['n'] == data['audit']['sensitivity']['n'],
           'sensitivity base')
    price = service['price_missing_by_score']
    ensure(sum(m for m, k in price) == g['n'] and price[-1][0] == g['ratings'][SCORE][0], 'pricing')
    ensure(sum(m-k for m, k in price) == sum(service['price']), 'price response')
    pilot = data['likeness']
    matched = pilot['all_three']
    v = data['venture']
    base, home, made, both_storage = v['storage']
    ensure(all(0 <= k <= n for n,k in (v['cremation'], v['undecided']))
           and sum(v[key][1] for key in ('cremation','undecided')) == base, 'ash routing')
    ensure(0 <= both_storage <= min(home, made) and home+made-both_storage <= base,
           'ash storage')
    keep, answered = v['ash_overlap']
    ensure(0 <= keep <= min(base, answered) and answered <= matched
           and answered-keep <= v['cremation'][0]+v['undecided'][0]-base, 'ash overlap')
    consult, wait, higher = v['production']
    ensure(0 <= higher <= wait <= consult <= matched and wait <= pilot['wait'], 'production')
    ensure(0 <= v['prior_custom'] <= matched, 'past customization')
    ensure(v['use'][0][0] == v['impressions'][0][0] == matched, 'product bases')
    for n, display, private, both_use in v['use']:
        ensure(0 <= both_use <= min(display,private) and display+private-both_use <= n <= matched,
               'product use')
    for n, imprint, avoid in v['impressions']:
        ensure(0 <= avoid <= imprint <= n <= matched, 'impressions')
    both = g['ceremony_keepsake'][0][0]
    ensure(0 <= pilot['ceremony_important'] <= both and
           0 <= matched - pilot['ceremony_important'] <= g['memorial'][0] - both,
           'likeness by ceremony')
    ensure(0 < matched <= pilot['wants_and_likeness'] <= g['memorial'][0], 'likeness subset')
    ensure(pilot['wants_and_likeness'] <= service['resembles']
           and matched <= service['custom']['accept_photos_videos'], 'likeness routing')
    ensure(0 <= pilot['prior_loss'] <= pilot['after_exclusions'] <= matched, 'likeness sensitivity')
    ensure(0 <= pilot['very_likely'] <= pilot['priced'] <= matched
           and 0 <= pilot['budget_2k_5k'] <= pilot['priced']
           and 0 <= pilot['wait'] <= matched, 'likeness preferences')
    return cohorts


def estimates(data):
    """Long-format results. Proportions and endpoints are in [0,1]."""
    cohorts = check(data)
    def row(field, criterion, k, m=None):
        if m is None:
            m = g['n']
        lo, hi = wilson(k, m)
        return [cohort, field, criterion, k, m, f'{k/m:.6f}', f'{lo:.6f}', f'{hi:.6f}']

    for cohort, g in cohorts.items():
        for i, intent in enumerate(('yes', 'undecided')):
            yield row('temporary_avoidance', 'given_keepsake_' + intent,
                      g['time_to_decide'][i], g['memorial'][i])
        both = g['ceremony_keepsake'][0][0]
        yield row('ceremony_keepsake', 'both_definite', both)
        yield row('ceremony_keepsake', 'no_definite_keepsake_given_important',
                  g['ceremony'][0] - both, g['ceremony'][0])
        yield row('ceremony_keepsake', 'depends_or_no_given_keepsake',
                  g['memorial'][0] - both, g['memorial'][0])
        for idx, threshold in enumerate(('4', '5')):
            for field, counts in g['ratings'].items():
                yield row(field, 'ge'+threshold, counts[idx])
            yield row('formal_and_avoid', 'both_ge'+threshold, g['joint'][threshold][0])
            yield row('ceremony_help_recovery', 'ge'+threshold, g['help'][idx], g['branch'])
        for field, count in g['actions'].items():
            yield row(field, 'selected', count)
        yield row('keep_and_avoid', 'both_selected', g['keep_avoid'][0])
        for label, k in zip(('important', 'maybe', 'no'), g['ceremony'], strict=True):
            yield row('ceremony', label, k)
        yield row('memorial_intention', 'yes_memorial', g['memorial'][0])
        for cutoff in (4, 5):
            for outcome in (4, 5):
                above, below = contrast(g, cutoff, outcome)
                for side, pair in [('ge', above), ('lt', below)]:
                    yield row('intent_by_emptiness', f'empty_{side}{cutoff}_score_ge{outcome}', *pair)
    cohort, g = 'experienced', cohorts['experienced']
    f = data['feelings']
    for key, value in f['selected'].items():
        yield row('emotion', key, value)
    for key, value in f['pairs'].items():
        yield row('emotion_pair', key, value)
    yield row('emotion', 'at_least_two_core', sum(f['core_count'][2:]))
    yield row('emotion', 'all_three_core', f['core_count'][3])
    yield row('emotion', 'multiple', f['any_multiple'])
    cohort, g = 'all', cohorts['all']
    n, s = g['n'], data['service']
    for field, count in s['custom'].items():
        yield row(field, 'ge4', count, s['resembles'])
    for field, count in s['requirements'].items():
        yield row('requirement_' + field, 'selected', count, s['requirements_n'])
    yield row('memento_resemblance_importance', 'ge4', s['resembles'], sum(g['memorial'][:2]))
    yield row('ceremony_prefer_private_coping', 'selected', s['private'], n-g['branch'])
    for label, k in zip(('lt_500', '2k_5k', '5k_10k', '10k_30k', 'ge_30k'), s['price'], strict=True):
        yield row('willingness_pay_band', label, k, sum(s['price']))
    pilot = data['likeness']
    yield row('likeness_preferences', 'keepsake_and_likeness', pilot['wants_and_likeness'])
    yield row('likeness_preferences', 'all_three', pilot['all_three'])
    v = data['venture']
    for key, k in zip(('consult','consult_wait','consult_wait_cost'), v['production'], strict=True):
        yield row('custom_process',key,k)
    for route in ['cremation','undecided']:
        total, keep = v[route]
        yield row('retain_ashes',route,keep,total)
    for key, k in zip(('home','made_into_keepsake','both'), v['storage'][1:], strict=True):
        yield row('ash_storage',key,k,v['storage'][0])
    yield row('likeness_fit','among_keep_ashes',v['ash_overlap'][0],v['storage'][0])
    cohort = 'experienced'
    yield row('likeness_preferences', 'all_three', pilot['prior_loss'], cohorts[cohort]['n'])
    cohort = 'sensitivity'
    yield row('likeness_preferences', 'all_three', pilot['after_exclusions'], data['audit']['sensitivity']['n'])
    cohort = 'likeness_preferences'
    for key, k in zip(('display','private','both'),v['use'][0][1:],strict=True):
        yield row('memorial_use',key,k,pilot['all_three'])
    yield row('impression','paw_or_nose',v['impressions'][0][1],pilot['all_three'])
    yield row('impression','also_temporary_avoidance',v['impressions'][0][2],v['impressions'][0][1])
    yield row('ceremony', 'depends_or_no', pilot['all_three'] - pilot['ceremony_important'],
              pilot['all_three'])
    for key in ('very_likely', 'wait'):
        yield row('memorial', key, pilot[key], pilot['all_three'])
    yield row('willingness_pay_band', '2k_5k', pilot['budget_2k_5k'], pilot['priced'])


def differences(data):
    """Two independent proportions only. Report effects, not selected p-values."""
    def row(population, comparison, a, b):
        diff, lo, hi = difference(a, b)
        return [population, comparison, *a, *b, f'{diff:.6f}', f'{lo:.6f}', f'{hi:.6f}']

    cohorts = check(data)
    for name, g in cohorts.items():
        for t in (4, 5):
            both, formal, avoid, neither = g['joint'][str(t)]
            yield row(name, f'avoid_ge{t}_by_formal_ge{t}',
                      (both, both + formal), (avoid, avoid + neither))
            for outcome in (4, 5):
                yield row(name, f'intent_ge{outcome}_by_empty_ge{t}', *contrast(g, t, outcome))
    for key, outcomes in data['feelings']['outcomes'].items():
        for outcome, (both, felt, result, neither) in outcomes.items():
            yield row('experienced', outcome + '_by_' + key, (both, both+felt), (result, result+neither))
    a, b = cohorts['experienced'], cohorts['other']
    for key in RATINGS:
        yield row('experienced_minus_other', key + '_ge4',
                  (a['ratings'][key][0], a['n']), (b['ratings'][key][0], b['n']))
    for key in ACTIONS:
        yield row('experienced_minus_other', key,
                  (a['actions'][key], a['n']), (b['actions'][key], b['n']))
    yield row('experienced_minus_other', 'both_ge4',
              (a['joint']['4'][0], a['n']), (b['joint']['4'][0], b['n']))
