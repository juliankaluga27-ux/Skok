"""Build the legacy Cydia package from the ARMv7 IPA."""
import hashlib
from pathlib import Path
import plistlib
import struct
import subprocess
import sys
import tempfile
import zipfile


def ad_hoc_armv7(binary, info, identifier):
    """Add an ad hoc CodeDirectory and hash the executable and Info.plist."""
    signed = bytearray(binary)
    if struct.unpack_from('<III', signed) != (0xfeedface, 12, 9):
        raise ValueError('Expected an ARMv7 Mach-O')
    count, commands_size = struct.unpack_from('<II', signed, 16)
    offset = 28
    linkedit = None
    for _ in range(count):
        command, length = struct.unpack_from('<II', signed, offset)
        if command == 0x1d:
            raise ValueError('The input IPA should be unsigned')
        if command == 1 and signed[offset+8:offset+24].rstrip(b'\0') == b'__LINKEDIT':
            linkedit = offset
        offset += length
    if linkedit is None or any(signed[offset:offset+16]) or offset != 28+commands_size:
        raise ValueError('Unexpected Mach-O layout')
    signed.extend(b'\0' * (-len(signed) % 16))
    signature_offset = len(signed)
    pages = (signature_offset + 4095) // 4096
    name = identifier.encode() + b'\0'
    sha1 = lambda value: hashlib.sha1(value).digest()
    directory_length = 48 + len(name) + 20 * (pages + 1)
    signature_length = 20 + directory_length
    struct.pack_into('<II', signed, 16, count+1, commands_size+16)
    struct.pack_into('<IIII', signed, offset, 0x1d, 16, signature_offset, signature_length)
    file_offset = struct.unpack_from('<I', signed, linkedit+32)[0]
    segment_length = signature_offset + signature_length - file_offset
    struct.pack_into('<I', signed, linkedit+28, (segment_length+4095)//4096*4096)
    struct.pack_into('<I', signed, linkedit+36, segment_length)
    directory = struct.pack('>9I4B2I', 0xfade0c02, directory_length, 0x20100, 2,
                            48+len(name)+20, 48, 1, pages, signature_offset,
                            20, 1, 0, 12, 0, 0)
    directory += name + sha1(info)
    directory += b''.join(sha1(signed[i:i+4096]) for i in range(0, signature_offset, 4096))
    return bytes(signed) + struct.pack('>5I', 0xfade0cc0, signature_length, 1, 0, 20) + directory


def package(ipa, destination):
    with tempfile.TemporaryDirectory() as work, zipfile.ZipFile(ipa) as archive:
        root = Path(work)
        app = root / 'Applications/Skok.app'
        prefix = 'Payload/Skok.app/'
        for name in archive.namelist():
            if not name.startswith(prefix) or name.endswith('/'):
                continue
            relative = Path(name[len(prefix):])
            if relative.is_absolute() or '..' in relative.parts:
                raise ValueError('Unexpected IPA path')
            target = app / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(archive.read(name))
        info = (app / 'Info.plist').read_bytes()
        plist = plistlib.loads(info)
        identifier = plist['CFBundleIdentifier']
        if identifier != 'pl.skok.nauka.legacy' or plist['CFBundleExecutable'] != 'Skok':
            raise ValueError('Unexpected app bundle')
        executable = app / 'Skok'
        executable.write_bytes(ad_hoc_armv7(executable.read_bytes(), info, identifier))
        executable.chmod(0o755)
        control = root / 'DEBIAN'
        control.mkdir()
        (control / 'control').write_text(f"""Package: {identifier}
Name: Skok
Version: {plist['CFBundleShortVersionString']}~beta1
Architecture: iphoneos-arm
Maintainer: Skok
Section: Education
Depends: firmware (>= 9.0)
Description: Lekcje angielskiego i cwiczenia ze sluchu offline na iOS ARMv7.
""", encoding='utf-8')
        for script in ('postinst', 'postrm'):
            path = control / script
            path.write_text('#!/bin/sh\nif command -v uicache >/dev/null 2>&1; then\n  su mobile -c uicache >/dev/null 2>&1 || uicache >/dev/null 2>&1 || true\nfi\nexit 0\n')
            path.chmod(0o755)
        root.chmod(0o755)
        subprocess.run(['dpkg-deb', '--root-owner-group', '-Zgzip', '-z9',
                        '--build', str(root), str(destination)], check=True)


if __name__ == '__main__':
    package(*sys.argv[1:])
