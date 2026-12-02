"""Offline structured-event minimisation. No network, detection, attribution or host changes."""
import argparse
import datetime as dt
import hashlib
import ipaddress
import json
import os
import re
from pathlib import Path
import sys

METHODS = {'GET', 'HEAD', 'POST', 'PUT', 'PATCH', 'DELETE', 'OPTIONS', 'OTHER'}
CATEGORIES = {'ENV', 'REPOSITORY', 'DIAGNOSTIC', 'BACKUP', 'TRAVERSAL', 'AUTH', 'HOMEPAGE', 'STATIC', 'API', 'HEALTH', 'OTHER'}
PROVENANCE = {'connection', 'trusted-proxy', 'application-audit', 'unverified'}


def normalise(record, allowed_hosts):
    if not isinstance(record, dict):
        raise ValueError('record is not an object')
    host = record.get('host')
    if (not isinstance(host, str) or len(host) > 253 or host not in allowed_hosts
        or not all(re.fullmatch(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?', label) for label in host.split('.'))):
        raise ValueError('host not in explicit scope')
    timestamp = record.get('timestamp')
    if not isinstance(timestamp, str) or len(timestamp) > 40:
        raise ValueError('invalid timestamp')
    instant = dt.datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
    if instant.tzinfo is None:
        raise ValueError('timestamp requires timezone')
    ip = record.get('source_ip')
    if not isinstance(ip, str) or '%' in ip or len(ip) > 45:
        raise ValueError('invalid IP')
    ip = str(ipaddress.ip_address(ip))
    method, category, status = record.get('method'), record.get('category'), record.get('status')
    if method not in METHODS or category not in CATEGORIES:
        raise ValueError('unknown category or method')
    if type(status) is not int or not 100 <= status <= 599:
        raise ValueError('invalid status')
    provenance = record.get('source_provenance', 'unverified')
    if provenance not in PROVENANCE:
        raise ValueError('invalid provenance')
    return {'timestamp': instant.astimezone(dt.timezone.utc).isoformat(), 'host': host,
            'source_ip': ip, 'source_provenance': provenance, 'method': method,
            'category': category, 'status': status}


def convert(source, destination, allowed_hosts, max_bytes=16 * 1024 * 1024, max_records=50000):
    source, destination = Path(source), Path(destination)
    if source.is_symlink() or destination.is_symlink() or source.resolve() == destination.resolve():
        raise ValueError('input/output path conflict')
    with source.open('rb') as stream:
        raw = stream.read(max_bytes + 1)
    if len(raw) > max_bytes:
        raise ValueError('input byte budget exceeded')
    lines = raw.splitlines()
    if len(lines) > max_records:
        raise ValueError('record budget exceeded')
    output, rejected = [], 0
    for line in lines:
        if len(line) > 65536:
            raise ValueError('line byte budget exceeded')
        try:
            item = normalise(json.loads(line), allowed_hosts)
        except (ValueError, TypeError, KeyError, OverflowError):
            rejected += 1
            continue
        output.append(json.dumps(item, sort_keys=True, separators=(',', ':')))
    payload = ('\n'.join(output) + ('\n' if output else '')).encode('utf-8')
    # Exclusive creation prevents overwrite, including an existing symlink.
    fd = os.open(destination, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, 'wb') as stream:
        stream.write(payload)
    return {'accepted': len(output), 'rejected': rejected,
            'sha256': hashlib.sha256(payload).hexdigest(), 'input_budget_complete': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', required=True)
    parser.add_argument('--output', required=True)
    parser.add_argument('--host', action='append', required=True, help='Explicit known route hostname; repeat for more sites')
    args = parser.parse_args()
    try:
        summary = convert(args.input, args.output, set(args.host))
    except (OSError, ValueError) as exc:
        # Do not print raw payloads, exception messages or secret-bearing paths.
        print(json.dumps({'error': type(exc).__name__, 'complete': False}), file=sys.stderr)
        return 1
    print(json.dumps(summary))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
