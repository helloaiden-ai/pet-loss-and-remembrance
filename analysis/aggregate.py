"""Private stage. Reduce the Chinese survey export to pre-specified count tables."""
import argparse
import csv
import json
from pathlib import Path

import pandas as pd

from .metrics import ACTIONS, AVOID, FORMAL, RATINGS, SCORE, check

ROOT = Path(__file__).resolve().parents[1]
# Zero-based positions in the export. Match wording as well as position before analysis.
FIELDS = {
    1: '提交时间', 4: '您的年龄', 14: '您家的宠物类型', 21: '您是否曾经经历过宠物离世',
    22: '当时最深刻的感受', 28: '很难想象没有它', 29: '强烈的空虚感', 30: '较长时间',
    31: '某种形式上', 32: '我可能会', 34: '妥善安置', 35: '正式的告别过程',
    36: '不希望再持续接触', 37: '是否需要为宠物举办', 38: '偏好的仪式类型',
    40: '由您自行设定', 44: '对情绪恢复的帮助程度', 45: '不需要告别仪式',
    47: '不通过告别仪式', 49: '处理宠物的遗骸', 51: '保留骨灰吗', 52: '如何保存',
    54: '留下些什么', 55: '像不像它本身',
    59: '直接联系', 60: '能接受哪些形式', 62: '主要用来', 64: '多张照片/视频',
    65: '多轮沟通', 66: '2-8周', 67: '支付较高费用', 68: '交给制作方',
    69: '做过以下行为', 70: '现实中真的会考虑', 71: '付出的金额', 72: '必须满足'
}
ITEMS = [
    'submission_date', 'age', 'species', 'prior_pet_loss', 'recalled_feelings',
    *list(RATINGS)[:4], 'coping_choices', 'loss_desire_proper_arrangement', FORMAL, AVOID, 'ceremony_need',
    'ceremony_type', 'ceremony_customization', 'perceived_ceremony_help',
    'reasons_against_ceremony', 'alternatives_to_ceremony', 'care_route', 'retain_ashes',
    'ash_storage', 'keepsake_intent',
    'resemblance_importance', 'direct_connection', 'physical_materials', 'memorial_use',
    'photos_or_video', 'repeat_consultations', 'wait_two_to_eight_weeks', 'higher_cost',
    'hand_over_belongings', 'past_actions', 'memorial_consideration', 'stated_budget', 'requirements'
]
SCALES = [28, 29, 30, 31, 34, 35, 36, 44, 55, 59, 64, 65, 66, 67, 68]
ACCEPT = ['memento_direct_connection', 'accept_photos_videos', 'accept_multiple_communications',
          'accept_waiting_time', 'accept_high_cost', 'accept_give_items']
INTENT = ['基本不会', '可能不会', '说不清', '有一定可能', '非常可能']
CEREMONY = ['是，我认为很重要', '看情况，可能有帮助', '不需要']
TYPES = ['正式，有流程的', '简单，私密的', '完全定制化的', '有专业机构安排的']
MEMORIAL = ['是，希望留下某种形式', '可能/还没想清楚', '不希望留下任何形式',
            '希望事情尽快结束，不想再接触相关事物']
PRICES = ['500 元以下', '2,000 – 5,000 元', '5,000 – 10,000 元',
          '10,000 – 30,000 元', '30,000 元以上']
FEEL = {'sadness': '巨大的悲伤', 'emptiness': '长时间的空虚', 'guilt': '愧疚感',
        'acceptance': '平静接受', 'other': '其他'}
ACT = {'act_keep_mementos': '望留下它的一些东西（毛发、物品等）',
       'act_seek_support': '寻找他人的支持', 'act_active_memorial': '主动寻找纪念方式',
       'act_ceremony_farewell': '通过某种仪式告别', 'act_avoid_reminders': '暂时回避相关事物',
       'act_symbolic_meaning': '寻找象征性的寄托', 'other': '其他'}
REQ = {'emotion': '能承载我对它的情感', 'relief': '能真正缓解失去的感受',
       'satisfaction': '纪念产品让我满意', 'durable': '能长期保存/可合葬',
       'safety': '整体过程专业、安全', 'privacy': '隐私与伦理被尊重',
       'respect': '沟通被尊重', 'no_harm': '不会让我二次伤害',
       'affordability': '价格在我心理可接受范围', 'brand': '品牌可信',
       'other': '其他', 'uncertain': '即使满足以上，我也未必会购买'}


def require(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def load_raw(path):
    header = pd.read_csv(path, encoding='utf-8-sig', nrows=0).columns
    require(len(header) == 75, 'Expected 75 columns. Check the questionnaire version.')
    for i, fragment in FIELDS.items():
        require(fragment in header[i] and '补充内容' not in header[i], f'Check column {i+1}')
    # Do not import identifiers, contact details or open text.
    frame = pd.read_csv(path, usecols=sorted(FIELDS), encoding='utf-8-sig',
                        dtype=str, keep_default_na=False)
    frame.columns = sorted(FIELDS)
    for i in frame:
        frame[i] = frame[i].str.strip()
    return frame


def select_many(column, options):
    """Split the full-width delimiter, never commas inside a label or amount."""
    tokens = column.map(lambda s: [v.strip() for v in s.split('；')] if s else [])
    known = set(options.values())
    require(tokens.map(lambda xs: set(xs) <= known and len(set(xs)) == len(xs)).all(),
            f'Unknown or repeated option in column {column.name}')
    return pd.DataFrame({key: tokens.map(lambda xs: value in xs)
                         for key, value in options.items()}, index=column.index)


def count(mask):
    return int(mask.sum())


def dist(s, options):
    return [count(s.eq(v)) for v in options]


def rating(s):
    return [count(s.ge(4)), count(s.eq(5))]


def cells(x, y):
    return [count(a & b) for a, b in ((x, y), (x, ~y), (~x, y), (~x, ~y))]


def ceremony_keepsake(p):
    """Keep uncertainty separate. Combine both responses declining a keepsake."""
    table = []
    for level in CEREMONY:
        yes, undecided, no, stop = dist(p.loc[p[37].eq(level), 54], MEMORIAL)
        table.append([yes, undecided, no + stop])
    return table


def time_to_decide(p, actions):
    """Cross two future preferences. Neither item measured a purchase or a delay."""
    avoid = actions.act_avoid_reminders
    return [count(p[54].eq(level) & avoid) for level in MEMORIAL[:2]]


def cohort(p, actions, scores):
    def intention(mask):
        return [count(mask), *rating(scores.loc[mask, SCORE])]

    empty = scores.attachment_strong_emptiness
    return {
        'n': len(p),
        'ratings': {col: rating(scores[col]) for col in RATINGS},
        'joint': {str(t): cells(scores[FORMAL].ge(t), scores[AVOID].ge(t)) for t in (4, 5)},
        'actions': {col: count(actions[col]) for col in ACTIONS},
        'keep_avoid': cells(actions.act_keep_mementos, actions.act_avoid_reminders),
        'empty_intent': [intention(empty.le(3)), intention(empty.eq(4)), intention(empty.eq(5))],
        'memorial': dist(p[54], MEMORIAL),
        'ceremony': dist(p[37], CEREMONY),
        'ceremony_keepsake': ceremony_keepsake(p),
        'time_to_decide': time_to_decide(p, actions),
        'branch': count(p[37].ne(CEREMONY[2])),
        'help': rating(pd.to_numeric(p[44])),
        'age_median': float(pd.to_numeric(p[4]).median()),
    }


def feelings(p, actions):
    """Only direct 'yes' answers enter this table. Negative cases are never imputed."""
    f = select_many(p[22], FEEL)
    core = f[['sadness', 'emptiness', 'guilt']]
    outcomes = {'memorial': p[54].eq(MEMORIAL[0]), 'support': actions.act_seek_support,
                'avoid': actions.act_avoid_reminders, 'ceremony': p[37].eq(CEREMONY[0])}
    return {
        'n': len(f),
        'selected': {k: count(f[k]) for k in f},
        'any_multiple': count(f.sum(axis=1).ge(2)),
        'core_count': dist(core.sum(axis=1), range(4)),
        'pairs': {a + '_' + b: count(core[a] & core[b])
                  for a, b in [('sadness', 'emptiness'), ('sadness', 'guilt'), ('emptiness', 'guilt')]},
        'outcomes': {name: {outcome: cells(core[name], y) for outcome, y in outcomes.items()}
                     for name in core},
    }


def validate(p):
    require(len(p) > 0, 'No responses')
    for col, opts in [(21, ['是', '否']), (37, CEREMONY), (38, TYPES + ['']),
                      (54, MEMORIAL), (70, INTENT), (71, PRICES + [''])]:
        require(p[col].isin(opts).all(), f'Unexpected value in column {col+1}')
    for col in [4, 14, 32, 69]:
        require(p[col].ne('').all(), f'Missing value in column {col+1}')
    for col in SCALES:
        require(p[col].isin(['', '1', '2', '3', '4', '5']).all(), f'Invalid rating in column {col+1}')
    for col in SCALES[:7]:
        require(p[col].ne('').all(), 'Review incomplete rating')
    branches = [
        ([22], p[21].eq('是')), ([38, 44], p[37].ne(CEREMONY[2])),
        ([45], p[37].eq(CEREMONY[2])), ([55], p[54].isin(MEMORIAL[:2])),
        (SCALES[9:], p[55].isin(['4', '5'])), ([71, 72], p[70].isin(INTENT[2:]))
    ]
    for cols, mask in branches:
        for i in cols:
            require(p[i].ne('').eq(mask).all(), f'Review routing in column {i+1}')


def venture(p, match, actions):
    """Keep care routing, use preferences and the custom production screen separate."""
    cremation = p[49].eq('火化')
    unsure = p[49].eq('没想过/不知道')
    keep = p[51].eq('是，希望保留')
    require(p[51].isin(['', '是，希望保留', '不保留']).all(), 'Review ash responses')
    require(p[51].ne('').equals(cremation | unsure), 'Review ash follow-up base')
    require(p[52].ne('').equals(keep), 'Review storage follow-up base')
    require(p.loc[match, [60, 62]].ne('').all().all(), 'Missing product responses')
    home = p[52].str.contains('放在家中特定位置', regex=False)
    made = p[52].str.contains('制作成纪念品', regex=False)
    consult = match & p[65].isin(['4','5'])
    wait = consult & p[66].isin(['4','5'])
    higher = wait & p[67].isin(['4','5'])
    show = p[62].str.contains('放在固定空间中安放与纪念', regex=False)
    private = p[62].str.contains('私密留存', regex=False)
    impression = p[60].str.contains('爪印/鼻纹', regex=False)
    avoid = actions.act_avoid_reminders
    valid_use = match & p[62].str.count('；').lt(2)
    valid_material = match & ~(p[60].str.contains('以上都不能接受') & p[60].str.contains('；'))
    return {
        'cremation': [count(cremation), count(cremation & keep)],
        'undecided': [count(unsure), count(unsure & keep)],
        'storage': [count(keep), count(home), count(made), count(home & made)],
        'ash_overlap': [count(keep & match), count(match & p[51].ne(''))],
        'production': [count(consult), count(wait), count(higher)],
        'prior_custom': count(match & p[69].str.contains('定制类消费', regex=False)),
        'use': [[count(g), count(g & show), count(g & private), count(g & show & private)]
                for g in (match, valid_use)],
        'impressions': [[count(g), count(g & impression), count(g & impression & avoid)]
                        for g in (match, valid_material)],
    }


def summarize(p):
    validate(p)
    yes = p[21].eq('是')
    actions = select_many(p[32], ACT)
    req = select_many(p[72], REQ)
    scores = pd.DataFrame({name: pd.to_numeric(p[col])
                           for name, col in zip(list(RATINGS)[:-1], SCALES[:7], strict=True)})
    scores[SCORE] = p[70].map(dict(zip(INTENT, range(1, 6), strict=True)))
    private = p[45].str.split('；').map(lambda xs: '更愿意自己安静面对' in xs)
    # Tensions across questions are sensitivity checks, not automatic exclusions.
    paid = ~yes & p[69].str.contains('殡葬/火化', regex=False)
    prolonged = ~yes & p[69].str.contains('持续数月以上', regex=False)
    reduced = p.loc[~(paid | prolonged)]
    # Intersect the actual answers. These are preferences, not orders or leads.
    wants = p[54].eq(MEMORIAL[0])
    likeness = p[55].isin(['4', '5'])
    photos = p[64].isin(['4', '5'])
    match = wants & likeness & photos
    dates = pd.to_datetime(p[1]).dt.date
    species = p[14].str.get_dummies(sep='；').astype(bool)
    service = {
        'private': count(private),
        'types': [dist(p.loc[p[37].eq(v), 38], TYPES) for v in CEREMONY[:2]],
        'setting_n': count(p[40].ne('')),
        'atmosphere': count(p[40].str.contains('整体氛围')),
        'space': count(p[40].str.contains('空间布置')),
        'resembles': count(p[55].isin(['4', '5'])),
        'custom': {name: count(p[i].isin(['4', '5']))
                   for name, i in zip(ACCEPT, SCALES[9:], strict=True)},
        'requirements_n': count(p[72].ne('')),
        'requirements': {key: count(req[key]) for key in list(REQ)[:10]},
        'intent': dist(p[70], INTENT),
        'price': dist(p[71], PRICES),
        'price_missing_by_score': [[len(s), count(s[71].eq(''))] for s in
                                   (p[p[70].isin(INTENT[:2])], p[p[70].eq(INTENT[2])],
                                    p[p[70].isin(INTENT[3:])])],
    }
    data = {
        'schema': 4,
        'venture': venture(p, match, actions),
        'audit': {
            'n': len(p), 'columns': 75, 'included': len(FIELDS),
            'start': str(dates.min()), 'end': str(dates.max()),
            'duplicates': count(p.drop(columns=[1]).duplicated()),
            'age_median': float(pd.to_numeric(p[4]).median()),
            'cats': count(species['猫']), 'dogs': count(species['狗']),
            'both_species': count(species['猫'] & species['狗']),
            'over_limit': {str(i+1): count(p[i].str.count('；').ge(limit))
                           for i, limit in [(47, 2), (52, 2), (62, 2), (72, 5)]},
            'bodypart_conflict': count(p[60].str.contains('以上都不能接受') & p[60].str.contains('；')),
            'flagged': cells(paid[~yes], prolonged[~yes]),
            'sensitivity': {'n': len(reduced), 'ceremony': dist(reduced[37], CEREMONY),
                            'ceremony_keepsake': ceremony_keepsake(reduced),
                            'time_to_decide': time_to_decide(reduced, actions.loc[reduced.index]),
                            'memorial': count(reduced[54].eq(MEMORIAL[0])),
                            'both': count(reduced[35].ge('4') & reduced[36].ge('4')),
                            'consider': count(reduced[70].isin(INTENT[3:])),
                            'very': count(reduced[70].eq(INTENT[-1]))},
        },
        'experienced': cohort(p[yes], actions[yes], scores[yes]),
        'other': cohort(p[~yes], actions[~yes], scores[~yes]),
        'feelings': feelings(p[yes], actions[yes]),
        'service': service,
        'likeness': {
            'ceremony_important': count(match & p[37].eq(CEREMONY[0])),
            'wants_and_likeness': count(wants & likeness),
            'all_three': count(match),
            'prior_loss': count(match & yes),
            'after_exclusions': count(match & ~(paid | prolonged)),
            'very_likely': count(match & p[70].eq(INTENT[-1])),
            'wait': count(match & p[66].isin(['4', '5'])),
            'priced': count(match & p[71].ne('')),
            'budget_2k_5k': count(match & p[71].eq(PRICES[1])),
        },
    }
    check(data)
    return data


def reconcile(p, legacy):
    """Optional cross-check. The previous recode never supplies inputs to the report."""
    old = pd.read_csv(legacy, encoding='utf-8-sig')
    require(len(p) == len(old), 'Different row counts')
    names = [*list(RATINGS)[:-1], 'ceremony_help_recovery', 'memento_resemblance_importance', *ACCEPT]
    for i, name in zip([4, *SCALES], ['age', *names], strict=True):
        require(pd.to_numeric(p[i]).fillna(-1).eq(old[name].fillna(-1)).all(),
                f'Row alignment failed for {name}')
    require(old.pet_loss_experience_class.eq(p[21].eq('否').astype(int)).all(), 'Review loss coding')
    require(old.filter(regex='^feel_').fillna(0).eq(0).all().all(), 'Review legacy emotion flags')
    require(old.willingness_pay_band.isna().eq(p[71].isin(['', PRICES[2]])).all(), 'Review price')
    print(f'{len(p)} rows aligned on age and 15 ratings. Legacy 0 = yes. '
          f'Recovered {count(p[22].ne(""))} emotion responses and {count(p[71].eq(PRICES[2]))} prices.')


def export(source, destination, legacy=None):
    p = load_raw(source)
    data = summarize(p)
    if legacy:
        reconcile(p, legacy)
    destination.mkdir(parents=True, exist_ok=True)
    with (destination / 'counts.json').open('w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write('\n')
    with (destination / 'quality.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['column_1based', 'item', 'answered', 'blank', 'role'])
        for col, keyword in zip(FIELDS, ITEMS, strict=True):
            role = 'audit' if col in [1, 47] else 'analysis'
            writer.writerow([col+1, keyword, count(p[col].ne('')), count(p[col].eq('')), role])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, help='Private 75-column Chinese survey CSV')
    parser.add_argument('--legacy', type=Path, help='Optional check against previous 111-column recode')
    parser.add_argument('--out', type=Path, default=ROOT / 'data')
    args = parser.parse_args()
    export(args.source, args.out, args.legacy)
