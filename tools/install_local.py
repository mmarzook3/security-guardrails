"""Install an unchanged local skill copy. Never overwrite existing skills/settings."""
import argparse,hashlib,json,os,shutil
from pathlib import Path

SOURCE=Path(__file__).resolve().parents[1]/'skills/security-guardrails'
def install(root):
    root=Path(root).expanduser();root.mkdir(parents=True,exist_ok=True)
    target=root/'security-guardrails'
    if target.exists() or target.is_symlink():raise FileExistsError('Existing installation; review before updating')
    if any(p.is_symlink() for p in SOURCE.rglob('*')):raise ValueError('Symlink in source')
    shutil.copytree(SOURCE,target,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    src={p.relative_to(SOURCE).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in SOURCE.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc'}
    dst={p.relative_to(target).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in target.rglob('*') if p.is_file()}
    if src!=dst:raise RuntimeError('Installed hashes differ; do not use until reviewed')
    return {'target':str(target),'files':len(src),'hashes_match':True}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host',choices=['codex','codex-legacy','claude'],required=True)
    args=parser.parse_args()
    roots={'codex':Path.home()/'.agents/skills','codex-legacy':Path(os.environ.get('CODEX_HOME',str(Path.home()/'.codex')))/'skills','claude':Path.home()/'.claude/skills'}
    print(json.dumps(install(roots[args.host])))
