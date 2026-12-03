"""Offline package checks and explicit-file ZIP creation; never publishes anything."""
import argparse,hashlib,ipaddress,json,re,zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SKILL='skills/security-guardrails/'
FILES=['README.md','LICENSE','SECURITY.md','.gitignore','.gitattributes','TEST-REPORT.md',
 'tools/install_local.py','tools/release_check.py','tests/test_sanitise_events.py',
 'tests/EVALUATION.md','tests/fixtures/incident.json','tests/fixtures/tenant_store.py','tests/fixtures/test_tenant_store.py',
 'tests/test_demo.py','demos/README.md','demos/run_demo.py','demos/tenant_store_fixed.py',
 'demos/render_preview.py','demos/TRANSCRIPT.txt','demos/demo.svg']
FILES += [SKILL+p for p in ['SKILL.md','LICENSE','agents/openai.yaml','assets/report-template.md',
 'references/secure-build.md','references/incident-evidence.md','references/live-hardening.md',
 'references/evidence-helper.md','scripts/sanitise_events.py']]
DOC_NETS=[ipaddress.ip_network(s) for s in ['192.0.2.0/24','198.51.100.0/24','203.0.113.0/24','127.0.0.0/8']]

def check():
    issues=[]
    for relative in FILES:
        p=ROOT/relative
        if p.is_symlink() or not p.is_file():issues.append('Missing file or symlink: '+relative);continue
        if p.stat().st_size>100000:issues.append('Oversized source file: '+relative)
        text=p.read_text(encoding='utf-8')
        for found in re.findall(r'(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])',text):
            try:ip=ipaddress.ip_address(found)
            except ValueError:continue
            if not any(ip in n for n in DOC_NETS):issues.append('Non-example IP literal in '+relative)
        if re.search(r'-----BEGIN (?:OPENSSH |RSA |EC )?PRIVATE KEY-----|\bsk-[A-Za-z0-9]{24,}|[A-Za-z]:[/\\]Users[/\\][^\s]+',text):
            issues.append('Potential private material in '+relative)
        if p.suffix=='.md':
            for link in re.findall(r'\]\(([^)]+)\)',text):
                if link.startswith(('https://','http://','#')):continue
                target=(p.parent/link.split('#',1)[0]).resolve()
                if not target.is_relative_to(ROOT) or not target.exists():issues.append('Invalid local reference in '+relative)
    entry=(ROOT/SKILL/'SKILL.md').read_text()
    if not entry.startswith('---\nname: security-guardrails\n'):issues.append('Unexpected skill identity/frontmatter')
    if len(entry.splitlines())>180:issues.append('Entrypoint exceeds progressive-disclosure budget')
    if '$security-guardrails' not in (ROOT/SKILL/'agents/openai.yaml').read_text():issues.append('Missing explicit Codex invocation')
    for p in ROOT.rglob('*'):
        relative=p.relative_to(ROOT)
        if any(x in relative.parts for x in ['.git','dist','.test-output','__pycache__']):continue
        if p.is_symlink():issues.append('Unexpected symlink in source tree')
        elif p.is_file() and relative.as_posix() not in FILES:issues.append('Unallowlisted source file: '+relative.as_posix())
    if issues:raise ValueError('\n'.join(issues))

def archive(destination,entries):
    with zipfile.ZipFile(destination,'w',compression=zipfile.ZIP_DEFLATED) as z:
        for source,name in entries:
            info=zipfile.ZipInfo(name,date_time=(2026,12,2,0,0,0));info.external_attr=0o644<<16;info.compress_type=zipfile.ZIP_DEFLATED
            z.writestr(info,(ROOT/source).read_bytes())
    with zipfile.ZipFile(destination) as z:
        expected={name for _,name in entries}
        if set(z.namelist())!=expected or z.testzip() is not None:raise ValueError('Archive verification failed')
        for source,name in entries:
            if z.read(name)!=(ROOT/source).read_bytes():raise ValueError('Archive content mismatch')
    return {'file':destination.name,'sha256':hashlib.sha256(destination.read_bytes()).hexdigest(),'bytes':destination.stat().st_size,'files':len(entries)}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--check-only',action='store_true');args=parser.parse_args()
    check()
    if args.check_only:
        print(json.dumps({'checks':'passed','files':len(FILES),'archives':'not changed'}));raise SystemExit(0)
    dist=ROOT/'dist';dist.mkdir(exist_ok=True)
    result=[archive(dist/'security-guardrails-0.1.0.zip',[(p,'security-guardrails/'+p[len(SKILL):]) for p in FILES if p.startswith(SKILL)]),
            archive(dist/'security-guardrails-source-0.1.0.zip',[(p,'security-guardrails-skill/'+p) for p in FILES])]
    (dist/'SHA256SUMS.txt').write_text(''.join(r['sha256']+'  '+r['file']+'\n' for r in result))
    print(json.dumps({'checks':'passed','privacyCheck':'heuristic, not a guarantee','archives':result},indent=2))
