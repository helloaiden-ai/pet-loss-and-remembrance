"""Build the portable report, GitHub figure and estimate tables from public counts."""
import argparse
import csv
import json
from pathlib import Path

from .metrics import ACTIONS, GROUPS, RATINGS, check, contrast, difference, differences, estimates, wilson

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / 'templates'


def read(name):
    return (TEMPLATES / name).read_text(encoding='utf-8').strip()


def html(data):
    cohorts = check(data)
    for name in cohorts:
        g = cohorts[name] = cohorts[name].copy()
        g['ci'] = {t: wilson(cells[0], g['n']) for t, cells in g['joint'].items()}
        g['contrasts'] = [difference(*contrast(g, t)) for t in (4, 5)]
    effects = {}
    for feeling, outcomes in data['feelings']['outcomes'].items():
        effects[feeling] = {key: difference((a, a+b), (c, c+d))
                            for key, (a, b, c, d) in outcomes.items()}
    model = dict(groups=cohorts, labels=GROUPS, ratings=RATINGS, actions=ACTIONS,
                 feelings=data['feelings'], effects=effects,
                 service=data['service'], audit=data['audit'], likeness=data['likeness'], venture=data['venture'])
    parts = {'SCENE': read('landscape.svg'), 'STYLE': read('report.css'),
             'N': str(data['audit']['n']), 'SCRIPT': read('report.js'),
             'MODEL': json.dumps(model, ensure_ascii=False).replace('<', r'\u003c')}
    result = read('report.html')
    for key, value in parts.items():
        result = result.replace('{{' + key + '}}', value)
    return result + '\n'


def product():
    page = read('product.html')
    for key, file in [('SCENE', 'landscape.svg'), ('STYLE', 'report.css'),
                      ('PRODUCT_STYLE', 'product.css'), ('WALKTHROUGH', 'product.js')]:
        page = page.replace('{{' + key + '}}', read(file))
    return page + '\n'


def figure(g):
    """One dot per response. No row order or participant identifiers are retained."""
    colors = ['#216653', '#91b8a7', '#cc8951', '#d8d6ca']
    labels = ['Both', 'Farewell only', 'Limit reminders only', 'Neither']
    cells, n = g['joint']['4'], g['n']
    circles, legend = [], []
    for i, (k, color, label) in enumerate(zip(cells, colors, labels, strict=True)):
        for _ in range(k):
            row, col = divmod(len(circles), 16)
            circles.append(f'<circle cx="{594 + col*29}" cy="{130 + row*29}" r="10" fill="{color}"/>')
        x = 56 + 258*i
        legend.append(f'<circle cx="{x}" cy="418" r="9" fill="{color}"/>'
                      f'<text x="{x+17}" y="425" font-size="19">{label}  ·  {k}</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 472" width="1080" height="472"
 role="img" aria-labelledby="heading" font-family="Segoe UI, Arial, sans-serif" fill="#193f36">
<title id="heading">{cells[0]} of {n} respondents with prior loss rated both items 4 or 5.</title>
<rect width="1080" height="472" rx="20" fill="#f8f6ef"/>
<text x="48" y="61" font-size="22" font-weight="600">A formal goodbye and fewer reminders</text>
<text x="1038" y="60" font-size="18" text-anchor="end">Prior loss group  ·  One dot per respondent</text>
<path d="M46 86H1034M46 373H1034" stroke="#cad6cb"/>
<text x="44" y="222" font-family="Georgia, serif" font-size="110" fill="#216653">{cells[0]/n:.1%}</text>
<text x="48" y="280" font-size="26" font-weight="600">{cells[0]} of {n} rated both items highly</text>
<text x="48" y="325" font-size="20" fill="#526a5f">Counting only 5s yields {g['joint']['5'][0]} of {n} instead.</text>
{''.join(circles)}
{''.join(legend)}
</svg>
"""


def emotion_figure(f):
    n = f['n']
    multiple = sum(f['core_count'][2:])
    lines = []
    items = [('sadness', 'Overwhelming sadness'), ('emptiness', 'Prolonged emptiness'), ('guilt', 'Guilt'),
             ('acceptance', 'Calm acceptance'), ('other', 'Other')]
    for i, (key, label) in enumerate(items):
        k, y = f['selected'][key], 128 + i * 49
        fill = '#216653' if i < 3 else '#9c7348'
        lines.append(f'<text x="413" y="{y+7}" font-size="18">{label}</text>'
                     f'<rect x="625" y="{y-8}" width="260" height="16" rx="4" fill="#e1e6dd"/>'
                     f'<rect x="625" y="{y-8}" width="{260*k/n:.2f}" height="16" rx="3" fill="{fill}"/>'
                     f'<text x="950" y="{y+7}" text-anchor="end">{k}</text>'
                     f'<text x="1040" y="{y+7}" text-anchor="end" font-weight="600">{k/n:.1%}</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="430" viewBox="0 0 1080 430"
 font-family="Segoe UI, Arial, sans-serif" font-size="19" fill="#193f36" role="img">
<title>Feelings recalled by {n} people after the death of a pet</title>
<rect width="1080" height="430" rx="18" fill="#f8f6ef"/>
<text x="42" y="58" font-weight="bold" font-size="26">What people remember after a pet dies</text>
<text x="1040" y="56" text-anchor="end">{n} respondents  ·  Multiple answers allowed</text>
<path d="M42 84H1040M42 359H1040" stroke="#cad6cb"/>
<text x="39" y="213" fill="#216653" font-family="Georgia, serif" font-size="104">{multiple/n:.0%}</text>
<text x="43" y="268" font-weight="bold" font-size="21">{multiple} of {n} selected at least two of</text>
<text x="43" y="306" font-weight="bold" font-size="21">sadness, emptiness and guilt.</text>
{''.join(lines)}
<text x="42" y="402" font-size="18" fill="#526a5f">{f['core_count'][3]} people selected all three. Each share uses the same base of {n}. The count cannot measure grief intensity.</text>
</svg>
"""


def build(dest=ROOT):
    data = json.loads((ROOT / 'data/counts.json').read_text(encoding='utf-8'))
    cohorts = check(data)
    outputs = {'docs/index.html': product(), 'docs/research.html': html(data),
               'docs/emotions.svg': emotion_figure(data['feelings']),
               'docs/overlap.svg': figure(cohorts['experienced'])}
    for name, result in outputs.items():
        path = dest / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(result, encoding='utf-8', newline='\n')
    (dest / 'data').mkdir(exist_ok=True)
    with (dest / 'data/estimates.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['group', 'measure', 'criterion', 'k', 'n', 'proportion', 'wilson_low', 'wilson_high'])
        writer.writerows(estimates(data))
    with (dest / 'data/differences.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['group', 'comparison', 'k_a', 'n_a', 'k_b', 'n_b', 'diff', 'newcombe_low', 'newcombe_high'])
        writer.writerows(differences(data))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ROOT)
    build(parser.parse_args().out)
