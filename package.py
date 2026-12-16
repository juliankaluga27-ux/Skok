"""Build every jailbreak/TrollStore package of Skok from the two unsigned IPAs.

  python package.py            -> Skok-<v>-*.deb and Skok-<v>-TrollStore.tipa

Package                      Arch              Path                    Jailbreaks
Legacy-ARMv7.deb             iphoneos-arm      /Applications           iOS 9-10 rootful (Pangu, Phoenix, h3lix, Home Depot, Yalu, doubleH3lix, Meridian)
Modern-rootful.deb           iphoneos-arm      /Applications           iOS 11-16 rootful (Electra, unc0ver, checkra1n, Chimera, Odyssey, Taurine, palera1n -f)
Modern-rootless.deb          iphoneos-arm64    /var/jb/Applications    iOS 15+ rootless (Dopamine, palera1n, XinaA15, NathanLR)
Modern-roothide.deb          iphoneos-arm64e   /Applications (jbroot)  iOS 15+ roothide (Dopamine RootHide, Bootstrap)
TrollStore.tipa              -                 -                       TrollStore 2 (iOS 14.0-16.6.1, 16.7 RC, 17.0)
"""
import io
import plistlib
import subprocess
import tempfile
import zipfile
from pathlib import Path

import sign

V = Path('VERSION').read_text().strip()
PREFIX = 'Payload/Skok.app/'

DESCRIPTION = ('Lekcje angielskiego z dyktandami, kurs o jailbreaku i nauka gry na pianinie. '
               'Dziala offline, postep zapisuje sie na urzadzeniu.')

REGISTER = {
    # Old Cydia uicache (iOS 9-10) has no -p and always rescans everything.
    'legacy': ('uicache', 'uicache'),
    'rootful': ('uicache -p /Applications/Skok.app || uicache',
                'uicache -u /Applications/Skok.app || uicache'),
    'rootless': ('uicache -p /var/jb/Applications/Skok.app || uicache -a',
                 'uicache -u /var/jb/Applications/Skok.app || uicache -a'),
    # roothide tools resolve /Applications inside the jbroot themselves.
    'roothide': ('uicache -p /Applications/Skok.app || uicache -a',
                 'uicache -u /Applications/Skok.app || uicache -a'),
}

VARIANTS = [
    # name, source IPA, Architecture, install root, Depends, uicache flavour
    ('Legacy-ARMv7', 'Legacy-ARMv7', 'iphoneos-arm', 'Applications',
     'firmware (>= 9.0), firmware (<< 11.0)', 'legacy'),
    ('Modern-rootful', 'Modern-ARM64', 'iphoneos-arm', 'Applications',
     'firmware (>= 11.0)', 'rootful'),
    ('Modern-rootless', 'Modern-ARM64', 'iphoneos-arm64', 'var/jb/Applications',
     'firmware (>= 15.0)', 'rootless'),
    ('Modern-roothide', 'Modern-ARM64', 'iphoneos-arm64e', 'Applications',
     'firmware (>= 15.0)', 'roothide'),
]


def read_app(ipa):
    """Return {relative path: bytes} of Payload/Skok.app with a fresh ad hoc signature."""
    files = {}
    with zipfile.ZipFile(ipa) as archive:
        for name in archive.namelist():
            if not name.startswith(PREFIX) or name.endswith('/'):
                continue
            relative = Path(name[len(PREFIX):])
            if relative.is_absolute() or '..' in relative.parts:
                raise ValueError('Unexpected IPA path')
            files[relative.as_posix()] = archive.read(name)
    plist = plistlib.loads(files['Info.plist'])
    if plist['CFBundleExecutable'] != 'Skok' or not plist['CFBundleIdentifier'].startswith('pl.skok.nauka.'):
        raise ValueError('Unexpected app bundle')
    files['Skok'] = sign.adhoc(files['Skok'], files['Info.plist'], plist['CFBundleIdentifier'])
    return files, plist


def script(command):
    return f'#!/bin/sh\nif command -v uicache >/dev/null 2>&1; then\n  {command}\nfi\nexit 0\n'


def build_deb(label, source, arch, root_dir, depends, flavour):
    files, plist = read_app(f'Skok-{V}-{source}-unsigned.ipa')
    identifier = plist['CFBundleIdentifier']
    destination = Path(f'Skok-{V}-{label}.deb')
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        app = root / root_dir / 'Skok.app'
        for name, data in files.items():
            target = app / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            target.chmod(0o755 if name == 'Skok' else 0o644)
        for directory in [root, *root.rglob('*')]:
            if directory.is_dir():
                directory.chmod(0o755)
        installed = sum(len(d) for d in files.values()) // 1024 + 1
        control = root / 'DEBIAN'
        control.mkdir()
        (control / 'control').write_text(f"""Package: {identifier}
Name: Skok
Version: {V}~beta1
Architecture: {arch}
Maintainer: Skok
Author: Skok
Section: Education
Depends: {depends}
Installed-Size: {installed}
Description: {DESCRIPTION}
""", encoding='utf-8')
        install, remove = REGISTER[flavour]
        (control / 'postinst').write_text(script(f'su mobile -c "{install}" >/dev/null 2>&1 || {install} >/dev/null 2>&1 || true'
                                                 if flavour == 'legacy' else f'{install} >/dev/null 2>&1 || true'))
        (control / 'postrm').write_text(script(f'case "$1" in remove|purge) {remove} >/dev/null 2>&1 || true;; esac'))
        for name in ('postinst', 'postrm'):
            (control / name).chmod(0o755)
        subprocess.run(['dpkg-deb', '--root-owner-group', '-Zgzip', '-z9',
                        '--build', str(root), str(destination)], check=True, stdout=subprocess.DEVNULL)
    return destination


def build_tipa():
    """TrollStore installs .tipa directly; ad hoc signing up front is the safest input for it."""
    files, _ = read_app(f'Skok-{V}-Modern-ARM64-unsigned.ipa')
    destination = Path(f'Skok-{V}-TrollStore.tipa')
    with zipfile.ZipFile(destination, 'w', zipfile.ZIP_DEFLATED) as out:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo(PREFIX + name)
            info.external_attr = (0o100000 | (0o755 if name == 'Skok' else 0o644)) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            out.writestr(info, data)
    return destination


if __name__ == '__main__':
    for variant in VARIANTS:
        print(build_deb(*variant))
    print(build_tipa())
