"""Build the static site published on GitHub Pages:

* APT repo for Cydia, Sileo, Zebra and Installer (Packages, Release, depictions)
* app source for KSign, ESign, Feather, AltStore, SideStore (apps.json) and Scarlet (scarlet.json)
* TrollStore .tipa, IPAs, the browser version and a landing page

    python make_repo.py [BASE_URL] [OUT_DIR]

BASE_URL defaults to https://<owner>.github.io/<repo>/ from GITHUB_REPOSITORY.
"""
import bz2
import datetime
import gzip
import hashlib
import html
import json
import lzma
import os
import plistlib
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw

V = Path('VERSION').read_text().strip()
TINT = '#6b5bd6'
BG = '#30286b'


def default_base():
    owner, _, repo = os.environ.get('GITHUB_REPOSITORY', 'juliankaluga27-ux/Skok').partition('/')
    return f'https://{owner.lower()}.github.io/{repo}/'


BASE = (sys.argv[1] if len(sys.argv) > 1 else default_base()).rstrip('/') + '/'
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else 'site')
TODAY = os.environ.get('SKOK_DATE') or datetime.date.today().isoformat()
# KSign i Feather czytaja daty jako pelny ISO 8601 ze strefa, jak w oficjalnym zrodle KSign
STAMP = TODAY + 'T12:00:00+00:00'

# Which package fits which jailbreak. Kept here so the landing page, depictions and README agree.
COMPAT = [
    ('iOS 9.0 – 10.3.4, 32 bit (A5–A6, np. iPad mini 1, iPhone 5)',
     'Phœnix, Home Depot, h3lix, p0laris, openpwnage, Pangu 9', 'rootful', 'Legacy-ARMv7.deb'),
    ('iOS 9.0 – 10.3.3, 64 bit (A7–A10)',
     'Pangu 9, Pangu 9.3, Yalu102, doubleH3lix, Meridian', 'rootful', 'Legacy-ARMv7.deb'),
    ('iOS 11.0 – 14.8.1 (A7–A14)',
     'Electra, unc0ver, checkra1n, Chimera, Odyssey, Taurine', 'rootful', 'Modern-rootful.deb'),
    ('iOS 15.0 – 16.x, palera1n w trybie rootful (-f)',
     'palera1n rootful (A8–A11)', 'rootful', 'Modern-rootful.deb'),
    ('iOS 15.0 – 18.x rootless',
     'Dopamine, palera1n, XinaA15, NathanLR, Serotonin', 'rootless (/var/jb)', 'Modern-rootless.deb'),
    ('iOS 15.0 – 17.x roothide',
     'Dopamine RootHide, Bootstrap (roothide)', 'roothide', 'Modern-roothide.deb'),
    ('iOS 14.0 – 16.6.1, 16.7 RC, 17.0 bez jailbreaku',
     'TrollStore 2', '—', 'TrollStore.tipa'),
    ('iOS 11+ bez jailbreaku (własny certyfikat lub Apple ID)',
     'KSign, ESign, Feather, Scarlet, AltStore, SideStore, Sideloadly', '—', 'Modern-ARM64-unsigned.ipa'),
]


def digest(data, name):
    return hashlib.new(name, data).hexdigest()


def control(deb):
    text = subprocess.run(['dpkg-deb', '-f', str(deb)], check=True, capture_output=True, text=True).stdout
    fields, key = {}, None
    for line in text.splitlines():
        if line[:1] in (' ', '\t') and key:
            fields[key] += '\n' + line
        elif ':' in line:
            key, value = line.split(':', 1)
            fields[key] = value.strip()
    return fields


def images():
    icon = Image.open('icon.png').convert('RGB')
    for name, size in [('CydiaIcon.png', 64), ('CydiaIcon@2x.png', 128), ('CydiaIcon@3x.png', 192), ('icon.png', 512)]:
        icon.resize((size, size), Image.Resampling.LANCZOS).save(OUT / name)
    banner = Image.new('RGB', (1052, 592), BG)
    art = icon.resize((360, 360), Image.Resampling.LANCZOS)
    banner.paste(art, (80, 116))
    draw = ImageDraw.Draw(banner)
    draw.rounded_rectangle((520, 250, 960, 262), 6, fill=TINT)
    draw.rounded_rectangle((520, 300, 860, 312), 6, fill='#8f84e6')
    draw.rounded_rectangle((520, 350, 760, 362), 6, fill='#8f84e6')
    banner.save(OUT / 'banner.png')


DESCRIPTION = ('Skok to kursy offline: angielski z dyktandami czytanymi przez dwóch lektorów US English, '
               '150 lekcji na poziomach Pre A1, A1, A2 i B1, nauka gry na pianinie z 16 piosenkami i trybem W rytmie oraz matematyka (beta, 100 lekcji). Zadania z błędami wracają w powtórkach po 1, 3 i 7 dniach. Nagrody za naukę w Strażniku. '
               'Postęp zapisuje się w pliku i zostaje po aktualizacji. Własne lekcje dodasz z pliku CSV albo utworzysz z AI (eksperyment, własny klucz OpenRouter lub Claude API).')


def depiction(identifier, rows, changelog):
    legacy = identifier.endswith('legacy')
    title = 'Skok (iOS 9–10, ARMv7)' if legacy else 'Skok (iOS 11+, ARM64)'
    table = [{'class': 'DepictionTableTextView', 'title': k, 'text': v} for k, v in [
        ('Wersja', f'{V}~beta1'), ('Identyfikator', identifier),
        ('Architektura', 'ARMv7' if legacy else 'ARM64 (działa też na arm64e)'),
        ('System', 'iOS 9.0 – 10.x' if legacy else 'iOS 11.0 i nowsze'),
    ]]
    compat = '\n'.join(f'* **{c[0]}** – {c[1]} → `{c[3]}`' for c in rows)
    sileo = {
        'minVersion': '0.1', 'class': 'DepictionTabView', 'tintColor': TINT,
        'headerImage': BASE + 'banner.png',
        'tabs': [
            {'tabname': 'Szczegóły', 'class': 'DepictionStackView', 'views': [
                {'class': 'DepictionMarkdownView', 'markdown': f'## {title}\n\n{DESCRIPTION}'},
                {'class': 'DepictionSeparatorView'}, *table,
                {'class': 'DepictionSeparatorView'},
                {'class': 'DepictionMarkdownView', 'markdown': '### Zgodność\n\n' + compat},
                {'class': 'DepictionMarkdownView',
                 'markdown': 'Paczki nie zostały jeszcze przetestowane na fizycznym urządzeniu. '
                             'Zgłoś wynik w Issues na GitHubie.'},
            ]},
            {'tabname': 'Zmiany', 'class': 'DepictionStackView', 'views': [
                {'class': 'DepictionMarkdownView', 'markdown': changelog}]},
        ]}
    items = ''.join(f'<tr><td>{html.escape(c[0])}</td><td>{html.escape(c[1])}</td><td>{html.escape(c[3])}</td></tr>' for c in rows)
    page = f"""<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title>
<style>body{{font:15px -apple-system,Helvetica,sans-serif;margin:0;padding:14px;background:#f4f3fb;color:#1d1a33}}
.card{{background:#fff;border-radius:10px;padding:12px;margin:0 0 12px}}h1{{font-size:20px;margin:0 0 6px}}
table{{border-collapse:collapse;width:100%;font-size:13px}}td{{border-top:1px solid #e4e1f5;padding:6px 4px;vertical-align:top}}
.muted{{color:#6c6890;font-size:13px}}</style></head><body>
<div class="card"><h1>{html.escape(title)}</h1><p>{html.escape(DESCRIPTION)}</p>
<p class="muted">Wersja {V}~beta1 · {identifier}</p></div>
<div class="card"><b>Zgodność</b><table>{items}</table></div>
<div class="card muted">Paczki nie zostały jeszcze przetestowane na fizycznym urządzeniu.</div></body></html>"""
    return sileo, page


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ('debs', 'ipa', 'depictions'):
        (OUT / sub).mkdir(parents=True)
    images()
    (OUT / '.nojekyll').write_text('')

    changelog = Path('CHANGELOG.md').read_text(encoding='utf-8').split('\n', 1)[1].strip()
    stanzas, identifiers = [], {}
    for deb in sorted(Path('.').glob(f'Skok-{V}-*.deb')):
        data = deb.read_bytes()
        target = OUT / 'debs' / deb.name
        shutil.copyfile(deb, target)
        fields = control(deb)
        identifier = fields['Package']
        identifiers.setdefault(identifier, []).append(deb.name)
        fields.update({
            'Filename': f'debs/{deb.name}', 'Size': str(len(data)),
            'MD5sum': digest(data, 'md5'), 'SHA1': digest(data, 'sha1'), 'SHA256': digest(data, 'sha256'),
            'Icon': BASE + 'CydiaIcon@2x.png', 'Homepage': BASE,
            'Depiction': f'{BASE}depictions/{identifier}.html',
            'SileoDepiction': f'{BASE}depictions/{identifier}.json',
            'Tag': 'purpose::uikit, role::enduser, compatible_min::ios9.0' if identifier.endswith('legacy')
                   else 'purpose::uikit, role::enduser, compatible_min::ios11.0',
        })
        stanzas.append('\n'.join(f'{k}: {v}' for k, v in fields.items()))
    if not stanzas:
        raise SystemExit('Brak paczek DEB, uruchom najpierw package.py')
    packages = ('\n\n'.join(stanzas) + '\n').encode()
    indexes = {'Packages': packages, 'Packages.gz': gzip.compress(packages, 9, mtime=0),
               'Packages.bz2': bz2.compress(packages, 9), 'Packages.xz': lzma.compress(packages)}
    for name, data in indexes.items():
        (OUT / name).write_bytes(data)
    release = ['Origin: Skok', 'Label: Skok', 'Suite: stable', f'Version: {V}', 'Codename: ios',
               'Architectures: iphoneos-arm iphoneos-arm64 iphoneos-arm64e', 'Components: main',
               'Description: Skok – kursy offline na iOS 9 i nowsze']
    for title, algo in [('MD5Sum', 'md5'), ('SHA1', 'sha1'), ('SHA256', 'sha256')]:
        release.append(title + ':')
        release += [f' {digest(d, algo)} {len(d)} {n}' for n, d in indexes.items()]
    (OUT / 'Release').write_text('\n'.join(release) + '\n')

    for identifier in identifiers:
        legacy = identifier.endswith('legacy')
        rows = [c for c in COMPAT if c[3].startswith('Legacy') == legacy and c[3].endswith('.deb')]
        sileo, page = depiction(identifier, rows, changelog)
        (OUT / 'depictions' / f'{identifier}.json').write_text(json.dumps(sileo, ensure_ascii=False, indent=1))
        (OUT / 'depictions' / f'{identifier}.html').write_text(page)
    (OUT / 'sileo-featured.json').write_text(json.dumps({
        'class': 'FeaturedBannersView', 'itemSize': '{263, 148}', 'itemCornerRadius': 10,
        'banners': [{'url': BASE + 'banner.png', 'title': 'Skok', 'package': 'pl.skok.nauka.modern', 'hideShadow': False}]}))

    # IPAs for sideloading and TrollStore
    ipas = {}
    for path in sorted(Path('.').glob(f'Skok-{V}-*.ipa')) + sorted(Path('.').glob(f'Skok-{V}-*.tipa')):
        shutil.copyfile(path, OUT / 'ipa' / path.name)
        ipas[path.name] = len(path.read_bytes())
    modern = f'Skok-{V}-Modern-ARM64-unsigned.ipa'
    with zipfile.ZipFile(modern) as archive:
        info = plistlib.loads(archive.read('Payload/Skok.app/Info.plist'))
    ipa_url = BASE + 'ipa/' + modern
    notes = changelog.split('\n')[0].lstrip('- ')
    app = {
        'name': 'Skok', 'bundleIdentifier': info['CFBundleIdentifier'], 'developerName': 'Skok',
        'subtitle': 'Angielski, pianino i matematyka offline', 'localizedDescription': DESCRIPTION,
        'iconURL': BASE + 'icon.png', 'tintColor': TINT.lstrip('#'), 'category': 'education',
        'versions': [{'version': info['CFBundleShortVersionString'], 'buildVersion': info['CFBundleVersion'],
                      'date': STAMP, 'localizedDescription': notes, 'downloadURL': ipa_url,
                      'size': ipas[modern], 'minOSVersion': info['MinimumOSVersion']}],
        'appPermissions': {},
        # flat fields read by ESign, KSign, Feather 1.x and AltStore before 2.0
        'version': info['CFBundleShortVersionString'], 'versionDate': STAMP, 'versionDescription': notes,
        'downloadURL': ipa_url, 'size': ipas[modern],
    }
    source = {
        'name': 'Skok', 'identifier': 'pl.skok.source', 'subtitle': 'Kursy offline na iOS',
        'description': DESCRIPTION, 'iconURL': BASE + 'icon.png',
        'website': BASE, 'tintColor': TINT.lstrip('#'), 'sourceURL': BASE + 'apps.json',
        'apps': [app],
    }
    (OUT / 'apps.json').write_text(json.dumps(source, ensure_ascii=False, indent=1))
    (OUT / 'scarlet.json').write_text(json.dumps({
        'META': {'repoName': 'Skok', 'repoIcon': BASE + 'icon.png'},
        'Edukacja': [{'name': 'Skok', 'version': app['version'], 'icon': app['iconURL'], 'down': ipa_url,
                      'category': 'Edukacja', 'banner': BASE + 'banner.png', 'description': DESCRIPTION,
                      'bundleID': app['bundleIdentifier']}]}, ensure_ascii=False, indent=1))

    web = Path(f'Skok-{V}.html')
    if web.exists():
        shutil.copyfile(web, OUT / 'Skok.html')
    # Wersja webowa jako aplikacja do zainstalowania (Android, komputer, iPhone przez Safari), dziala offline
    (OUT / 'manifest.webmanifest').write_text(json.dumps({
        'name': 'Skok', 'short_name': 'Skok', 'lang': 'pl', 'start_url': 'Skok.html', 'scope': './',
        'display': 'standalone', 'orientation': 'any', 'background_color': '#f6f7fc', 'theme_color': BG,
        'icons': [{'src': 'icon.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
                  {'src': 'CydiaIcon@3x.png', 'sizes': '192x192', 'type': 'image/png'}]}, ensure_ascii=False))
    (OUT / 'sw.js').write_text(f"""var CACHE='skok-{V}';
self.addEventListener('install',function(e){{self.skipWaiting();e.waitUntil(caches.open(CACHE).then(function(c){{return c.addAll(['Skok.html','icon.png','manifest.webmanifest'])}}))}});
self.addEventListener('activate',function(e){{e.waitUntil(caches.keys().then(function(k){{return Promise.all(k.filter(function(n){{return n!==CACHE}}).map(function(n){{return caches.delete(n)}}))}}))}});
self.addEventListener('fetch',function(e){{if(e.request.method!=='GET')return;e.respondWith(fetch(e.request).then(function(r){{if(r.ok&&new URL(e.request.url).origin===location.origin){{var copy=r.clone();caches.open(CACHE).then(function(c){{c.put(e.request,copy)}})}}return r}}).catch(function(){{return caches.match(e.request,{{ignoreSearch:true}})}}))}});
""")
    (OUT / 'index.html').write_text(landing(ipas), encoding='utf-8')


def landing(ipas):
    repo = BASE
    src = BASE + 'apps.json'
    tipa = BASE + f'ipa/Skok-{V}-TrollStore.tipa'

    def link(label, href, note=''):
        return f'<a class="btn" href="{html.escape(href)}">{label}</a>' + (f'<span class="muted">{note}</span>' if note else '')

    rows = ''.join(f'<tr><td>{html.escape(a)}</td><td>{html.escape(b)}</td><td>{html.escape(c)}</td>'
                   f'<td><a href="{html.escape(dl(d))}">{html.escape(d)}</a></td></tr>' for a, b, c, d in COMPAT)
    return f"""<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Skok – repozytorium</title>
<link rel="apple-touch-icon" href="CydiaIcon@3x.png">
<style>body{{font:15px -apple-system,Helvetica,Arial,sans-serif;margin:0;background:#f4f3fb;color:#1d1a33}}
header{{background:{BG};color:#fff;padding:20px 16px}}header img{{width:56px;height:56px;border-radius:13px;float:left;margin-right:12px}}
h1{{margin:4px 0;font-size:24px}}h2{{font-size:17px;margin:0 0 8px}}main{{max-width:760px;margin:auto;padding:12px}}
.card{{background:#fff;border-radius:12px;padding:14px;margin-bottom:12px}}
.btn{{display:inline-block;background:{TINT};color:#fff;text-decoration:none;border-radius:8px;padding:8px 12px;margin:0 6px 6px 0}}
code{{background:#ecebf7;border-radius:4px;padding:2px 4px;word-break:break-all}}.muted{{color:#6c6890;font-size:13px}}
table{{border-collapse:collapse;width:100%;font-size:13px}}td,th{{border-top:1px solid #e4e1f5;padding:6px 4px;text-align:left;vertical-align:top}}
</style></head><body><header><img src="CydiaIcon@2x.png" alt=""><h1>Skok {V} beta</h1>
<div>Angielski z dyktandami i pianino – offline</div><div style="clear:both"></div></header><main>
<div class="card"><h2>Menedżer pakietów (jailbreak)</h2>
<p>Adres repozytorium: <code>{repo}</code></p>
{link('Cydia', 'cydia://url/https://cydia.saurik.com/api/share#?source=' + repo)}
{link('Sileo', 'sileo://source/' + repo)}
{link('Zebra', 'zbra://sources/add/' + repo)}
{link('Installer', 'installer://add/repo=' + repo)}
<p class="muted">Menedżer sam wybierze wariant dla architektury: iphoneos-arm (rootful), iphoneos-arm64 (rootless) albo iphoneos-arm64e (roothide).
Szukaj pakietu „Skok”.</p></div>
<div class="card"><h2>Bez jailbreaku</h2>
<p>Źródło aplikacji: <code>{src}</code></p>
{link('TrollStore', 'apple-magnifier://install?url=' + tipa)}
{link('AltStore', 'altstore://source?url=' + src)}
{link('SideStore', 'sidestore://source?url=' + src)}
{link('KSign', 'ksign://source/' + src)}
{link('Zainstaluj w KSign', 'ksign://install/' + BASE + 'ipa/Skok-' + V + '-Modern-ARM64-unsigned.ipa')}
{link('Feather', 'feather://source/' + src)}
{link('ESign', 'esign://addsource?url=' + src)}
<p class="muted">Przycisk TrollStore działa, gdy w TrollStore włączono obsługę adresów URL.</p>
<p>Ręcznie: w KSign otwórz Sources, dotknij + i wklej adres źródła zakończony na apps.json (nie sam adres repozytorium). Tak samo w Scarlet i innych podpisywarkach.
Scarlet może też czytać <code>{BASE}scarlet.json</code>.</p>
<p>{link('Pobierz IPA', BASE + 'ipa/Skok-' + V + '-Modern-ARM64-unsigned.ipa')}
{link('Pobierz .tipa', tipa)}
{link('Wersja w przeglądarce', BASE + 'Skok.html')}</p></div>
<div class="card"><h2>Który plik wybrać?</h2><table><tr><th>System i urządzenie</th><th>Jailbreak / narzędzie</th><th>Typ</th><th>Plik</th></tr>{rows}</table>
<p class="muted">iOS 11 i nowsze nie uruchamiają kodu 32-bitowego, dlatego od iOS 11 używany jest wariant ARM64.
Paczki nie zostały jeszcze przetestowane na fizycznym urządzeniu.</p></div>
<p class="muted">Kod źródłowy: <a href="https://github.com/{os.environ.get('GITHUB_REPOSITORY', 'juliankaluga27-ux/Skok')}">GitHub</a></p>
</main></body></html>"""


def dl(name):
    folder = 'debs' if name.endswith('.deb') else 'ipa'
    return f'{BASE}{folder}/Skok-{V}-{name}'


if __name__ == '__main__':
    main()
