#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Sign any installed kernel modules exporting GKI protected symbols."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--kout', type=Path, required=True)
    p.add_argument('--mod-dir', type=Path, required=True)
    args = p.parse_args()

    exports_h = args.kout / 'include/generated/gki_module_protected_exports.h'
    if not exports_h.is_file():
        return
    protected = set(re.findall(r'"([^"]+)"', exports_h.read_text()))
    if not protected:
        return

    config_text = (args.kout / '.config').read_text()
    match = re.search(r'^CONFIG_MODULE_SIG_HASH="(\w+)"', config_text, re.M)
    if not match:
        return
    algorithm = match.group(1)

    nm = shutil.which('llvm-nm') or 'nm'
    sign_file = args.kout / 'scripts/sign-file'
    key = args.kout / 'certs/signing_key.pem'
    cert = args.kout / 'certs/signing_key.x509'

    for ko in sorted(args.mod_dir.rglob('*.ko')):
        symbols = subprocess.check_output([nm, '--defined-only', str(ko)], text=True)
        exports = {part.removeprefix('__ksymtab_') for part in symbols.split() if part.startswith('__ksymtab_')}
        if exports & protected:
            subprocess.run([str(sign_file), algorithm, str(key), str(cert), str(ko)], check=True)


if __name__ == '__main__':
    main()
