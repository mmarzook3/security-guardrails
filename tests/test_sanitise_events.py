import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'skills/security-guardrails/scripts/sanitise_events.py'
spec = importlib.util.spec_from_file_location('sanitiser', SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class EvidenceTests(unittest.TestCase):
    def event(self, **changes):
        return dict(timestamp='2026-01-01T12:00:00+02:00', host='app.example.test',
                    source_ip='198.51.100.17', method='GET', category='ENV', status=404, **changes)

    def test_secret_fields_dropped(self):
        e=self.event(password='SYNTHETIC_DO_NOT_EXPORT',uri='/SYNTHETIC_DO_NOT_EXPORT',headers={'Cookie':'SYNTHETIC_DO_NOT_EXPORT'})
        result=module.normalise(e,{'app.example.test'})
        self.assertNotIn('SYNTHETIC',json.dumps(result));self.assertEqual(len(result),7)

    def test_utc_and_unverified_default(self):
        r=module.normalise(self.event(),{'app.example.test'})
        self.assertEqual(r['timestamp'],'2026-01-01T10:00:00+00:00')
        self.assertEqual(r['source_provenance'],'unverified')

    def test_reject_bad_fields(self):
        variants=[('host','evil.example.test'),('source_ip','198.51.100.17\ncommand'),('source_ip',123),
                  ('method','SECRET'),('category','raw/private/path'),('status',True),('status',700),
                  ('timestamp','2026-01-01T12:00:00'),('source_provenance','verified-by-magic')]
        for field,value in variants:
            with self.subTest(field=field,value=value):
                e=self.event();e[field]=value
                with self.assertRaises(ValueError):module.normalise(e,{'app.example.test'})

    def test_ipv6(self):
        e=self.event();e['source_ip']='2001:db8::1'
        self.assertEqual(module.normalise(e,{'app.example.test'})['source_ip'],'2001:db8::1')

    def test_invalid_hostname_even_if_allowlisted(self):
        for host in ['app..example.test','app.example.test:secret','app.example.test\nsecret']:
            e=self.event();e['host']=host
            with self.assertRaises(ValueError):module.normalise(e,{host})

    def test_unhashable_input_is_rejected_without_content(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);e=self.event();e['method']={'secret':'SYNTHETIC_DO_NOT_EXPORT'}
            (p/'input').write_text(json.dumps(e))
            r=module.convert(p/'input',p/'output',{'app.example.test'})
            self.assertEqual((r['accepted'],r['rejected']),(0,1))
            self.assertEqual((p/'output').read_text(),'')

    def test_real_cli_redaction_and_rejections(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);src=p/'input.jsonl';dest=p/'safe.jsonl'
            src.write_text(json.dumps(self.event(token='SYNTHETIC_DO_NOT_EXPORT'))+'\nnot-json-SYNTHETIC_DO_NOT_EXPORT\n')
            r=subprocess.run([sys.executable,str(SCRIPT),'--input',str(src),'--output',str(dest),'--host','app.example.test'],capture_output=True,text=True)
            self.assertEqual(r.returncode,0);summary=json.loads(r.stdout)
            self.assertEqual((summary['accepted'],summary['rejected']),(1,1))
            self.assertNotIn('SYNTHETIC',dest.read_text()+r.stdout+r.stderr)
            if os.name=='posix':self.assertEqual(dest.stat().st_mode&0o777,0o600)

    def test_never_overwrites(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);src=p/'input';dest=p/'existing';src.write_text(json.dumps(self.event()));dest.write_text('preserve')
            with self.assertRaises(FileExistsError):module.convert(src,dest,{'app.example.test'})
            self.assertEqual(dest.read_text(),'preserve')
            with self.assertRaises(ValueError):module.convert(src,src,{'app.example.test'})

    def test_budget_failure_creates_no_output(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);src=p/'input';dest=p/'safe';src.write_text(json.dumps(self.event())+'\n'+json.dumps(self.event()))
            for options in [{'max_bytes':5},{'max_records':1}]:
                with self.subTest(options=options):
                    with self.assertRaises(ValueError):module.convert(src,dest,{'app.example.test'},**options)
                    self.assertFalse(dest.exists())

    def test_oversized_line(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);src=p/'input';src.write_bytes(b'x'*65537)
            with self.assertRaises(ValueError):module.convert(src,p/'output',{'app.example.test'})

    def test_error_output_contains_no_secret_path(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            r=subprocess.run([sys.executable,str(SCRIPT),'--input',str(p/'SYNTHETIC_DO_NOT_EXPORT'),'--output',str(p/'out'),'--host','app.example.test'],capture_output=True,text=True)
            self.assertNotEqual(r.returncode,0);self.assertNotIn('SYNTHETIC',r.stderr+r.stdout)

if __name__=='__main__':unittest.main()
