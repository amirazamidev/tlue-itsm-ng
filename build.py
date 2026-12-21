import base64,hashlib
from pathlib import Path
out="""#!/usr/bin/env bash
set -euo pipefail
mode=${1:-install}
case "$mode" in check|install|update|restore|verify) ;; *) exit 2;; esac
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cd "$tmp"
"""
for name in ['install.py','fa_IR.mo','logo.png','tlue.css']:
 data=Path(name).read_bytes()
 out+=f"base64 -d > {name} <<'PAYLOAD'\n{base64.encodebytes(data).decode()}PAYLOAD\necho '{hashlib.sha256(data).hexdigest()}  {name}' | sha256sum -c -\n"
out+="""
if [[ $mode == verify ]]; then exit 0; fi
if [[ $EUID != 0 || ! -f /usr/share/itsm-ng/inc/define.php ]]; then
 echo 'Run as root inside the ITSM-NG container.' >&2
 exit 1
fi
for tool in python3 php runuser; do command -v "$tool" >/dev/null || { echo "Missing $tool"; exit 1; }; done
if [[ $mode == update ]]; then mode=install; fi
python3 install.py "$mode"
if [[ $mode != check ]]; then
 cd /usr/share/itsm-ng
 runuser -u www-data -- php -r 'require "inc/includes.php"; $c=Config::getCache("cache_trans","core",true); if ($c && !$c->clear()) {exit(1);}'
 runuser -u www-data -- php bin/console itsmng:system:clear_cache
fi
"""
Path('install.sh').write_bytes(out.encode())
