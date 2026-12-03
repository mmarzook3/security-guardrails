"""Render the actual offline-demo transcript as a static, script-free SVG."""
import html
from pathlib import Path
from run_demo import run

HERE=Path(__file__).resolve().parent
text=run()
lines=text.splitlines()
assert max(map(len,lines))<100
height=110+len(lines)*24
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="{height}" viewBox="0 0 1100 {height}" role="img" aria-labelledby="title desc">',
     '<title id="title">Security Guardrails: actual offline demo output</title>',
     '<desc id="desc">Tenant tests go from one of four passing to four of four. Synthetic sensitive fields are removed. Deployment stays blocked. This is not a live AI recording.</desc>',
     f'<rect width="1100" height="{height}" rx="18" fill="#101923"/>',
     '<path d="M24 60H1076" stroke="#334252"/>',
     '<text x="32" y="39" font-family="Consolas,DejaVu Sans Mono,monospace" font-size="16" fill="#b8c6d4">python demos/run_demo.py</text>']
for index,line in enumerate(lines):
    color='#f3bf69' if 'BLOCKED:' in line else '#8ed7ac' if ('passed' in line or line.startswith('PASS:')) else '#dbe4ec'
    svg.append(f'<text x="32" y="{94+index*24}" font-family="Consolas,DejaVu Sans Mono,monospace" font-size="15" fill="{color}">{html.escape(line)}</text>')
svg.append('</svg>')
(HERE/'demo.svg').write_text('\n'.join(svg)+'\n',encoding='utf-8',newline='\n')
(HERE/'TRANSCRIPT.txt').write_text(text,encoding='utf-8',newline='\n')
print('Rendered demo.svg and TRANSCRIPT.txt from a successful demo run.')
