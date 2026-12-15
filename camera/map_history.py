"""Navigation for local reports, without rewriting stored experiments."""
import json
from html import escape
from datetime import datetime
from urllib.parse import quote


def reports(root):
    entries = []
    for path in root.glob('*/reconstruction/*/index.html'):
        kind = path.parent.name
        if kind not in ('angular-v2', 'explore'):
            continue
        name = path.parents[2].name
        try:
            stamp = datetime.strptime(name[:15], '%Y%m%d-%H%M%S').strftime('%d/%m/%Y · %H:%M:%S')
        except ValueError:
            stamp = name
        label = '2D + 3D · mapa angular'
        if kind == 'angular-v2':
            try:
                info = json.loads(path.with_name('report.json').read_text())
            except (OSError, ValueError):
                label = 'Relatório angular'
            else:
                label = '2D' if info.get('failure') else '2D + 3D · experimental'
                if not info.get('failure') and not info.get('accepted'):
                    label += ' sem validação'
        entries.append(dict(name=name, kind=kind, label=f'{stamp} · {label}',
                            url=f'/results/{quote(name, safe="")}/reconstruction/{kind}/index.html'))
    return sorted(entries, key=lambda e: (e['name'], e['kind']), reverse=True)


def with_history(body, root, current):
    options = []
    for entry in reports(root):
        active = ' selected' if current == entry['url'] else ''
        options.append(f'<option value="{escape(entry["url"])}"{active}>{escape(entry["label"])}</option>')
    nav = ('<nav style="display:flex;align-items:center;flex-wrap:wrap;gap:12px;margin:12px 0">'
           '<label for="savedMaps" style="color:#76e7ca;font-weight:600">Histórico 2D / 3D</label>'
           '<select id="savedMaps" style="max-width:100%;min-width:0" onchange="location.href=this.value">'
           + ''.join(options) + '</select>'
           '<a href="/" style="color:#76e7ca">Câmera</a></nav>')
    return body.replace(b'</header>', b'</header>'+nav.encode(), 1)
