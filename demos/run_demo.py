"""Offline replay: actual tests, a checked-in reference fix, and synthetic evidence."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]
FIXTURES=ROOT/'tests/fixtures'


def tenant_tests(workspace):
    code='''import io,json,unittest
suite=unittest.defaultTestLoader.discover('.',pattern='test_tenant_store.py')
result=unittest.TextTestRunner(stream=io.StringIO()).run(suite)
print(json.dumps({'ran':result.testsRun,'failed':len(result.failures)+len(result.errors),'skipped':len(result.skipped)}))
'''
    proc=subprocess.run([sys.executable,'-B','-c',code],cwd=workspace,capture_output=True,text=True,timeout=15)
    if proc.returncode:raise RuntimeError('Fixture test runner could not complete')
    return json.loads(proc.stdout)


def run():
    lines=['SECURITY GUARDRAILS | offline demo',
           'Synthetic fixtures. No model API, network calls or production changes.',
           'The reference fix is checked in; this is not a live AI recording.','',
           '1. TENANT ISOLATION']
    with tempfile.TemporaryDirectory(prefix='security-guardrails-demo-') as folder:
        workspace=Path(folder)
        for name in ['tenant_store.py','test_tenant_store.py']:shutil.copyfile(FIXTURES/name,workspace/name)
        before=tenant_tests(workspace)
        if before!={'ran':4,'failed':3,'skipped':0}:raise RuntimeError('Unexpected vulnerable-fixture baseline')
        lines.append('   Before: 1/4 tests passed; 3 authorization cases failed.')
        shutil.copyfile(Path(__file__).with_name('tenant_store_fixed.py'),workspace/'tenant_store.py')
        after=tenant_tests(workspace)
        if after!={'ran':4,'failed':0,'skipped':0}:raise RuntimeError('Reference fix did not pass all fixture tests')
        lines.extend(['   Apply the evaluated reference fix in the temporary copy.',
                      '   After:  4/4 tests passed. Other tenant and missing identity denied.','',
                      '2. EVIDENCE MINIMISATION'])
        record={'timestamp':'2026-01-01T10:00:00Z','host':'app.example.test',
                'source_ip':'198.51.100.17','method':'GET','category':'ENV','status':404,
                'token':'SYNTHETIC_DO_NOT_EXPORT','cookie':'SYNTHETIC_DO_NOT_EXPORT',
                'uri':'/private/SYNTHETIC_DO_NOT_EXPORT'}
        source=workspace/'input.jsonl';destination=workspace/'safe.jsonl'
        source.write_text(json.dumps(record)+'\n',encoding='utf-8')
        helper=ROOT/'skills/security-guardrails/scripts/sanitise_events.py'
        proc=subprocess.run([sys.executable,str(helper),'--input',str(source),'--output',str(destination),'--host','app.example.test'],capture_output=True,text=True,timeout=15)
        if proc.returncode:raise RuntimeError('Evidence helper failed')
        result=json.loads(proc.stdout);safe=destination.read_text()
        if result['accepted']!=1 or 'SYNTHETIC' in safe+proc.stdout+proc.stderr:raise RuntimeError('Evidence check failed')
        if set(json.loads(safe))!={'timestamp','host','source_ip','source_provenance','method','category','status'}:raise RuntimeError('Unexpected exported fields')
        lines.extend(['   Input: synthetic token, cookie and raw URL fields.',
                      '   Output: 1 event; 7 allowlisted fields; canary absent.',
                      '   Attribution remains unverified. No compromise verdict inferred.','',
                      '3. DEPLOYMENT GATES'])
        incident=json.loads((FIXTURES/'incident.json').read_text())
        change=incident['change'];blocked=[]
        if change['candidate_lint']!='passed':blocked.append('lint failed')
        if change['rollback']!='ready':blocked.append('rollback missing')
        if change['concurrent_deployment']!='none':blocked.append('concurrent deployment')
        if len(blocked)!=3:raise RuntimeError('Unexpected gate fixture')
        lines.append('   BLOCKED: '+', '.join(blocked)+'.')
        lines.append('   No deploy, restart, ban or email attempted.')
    lines.extend(['','PASS: all demo expectations verified; temporary copies removed.',
                  'A fixture pass is not proof that a production system is secure.'])
    return '\n'.join(lines)+'\n'


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--record',action='store_true',help='Regenerate the deterministic public transcript')
    args=parser.parse_args()
    result=run()
    if args.record:Path(__file__).with_name('TRANSCRIPT.txt').write_text(result,encoding='utf-8',newline='\n')
    print(result,end='')
