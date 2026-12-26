"""Check file digests and optionally replay computational evidence offline."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent


def data(p):
    return json.loads(p.read_bytes())


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(ok, msg):
    if not ok:
        raise SystemExit(msg)


def local(name):
    p = (BASE / name).resolve()
    check(BASE in p.parents and p.is_file(), 'Bad or missing path ' + name)
    return p


def hashes():
    files = data(BASE / 'SHA256SUMS.json')
    for name, expected in files.items():
        check(sha(local(name).read_bytes()) == expected, 'Digest failed for ' + name)
    print('Verified', len(files), 'file digests.')


def jobs():
    if (BASE / 'evidence.json').is_file():
        catalogs = [BASE / 'evidence.json']
    else:
        catalogs = sorted(BASE.glob('entries/*/evidence.json'))
    seen = {}
    for p in catalogs:
        for run in data(p):
            root = p.parent / 'code'
            script = root / run['file']
            check(script.parent == root and script.resolve().is_relative_to(BASE), 'Bad script path')
            check(sha(script.read_bytes()) == run['sha256'], 'Program digest failed for ' + script.name)
            for name, digest in run['inputs'].items():
                q = root / name
                check(q.parent == root and q.resolve().is_relative_to(BASE), 'Bad data path')
                check(sha(q.read_bytes()) == digest, 'Input digest failed for ' + name)
            key = run['id']
            check(key not in seen or seen[key][0] == run, 'Conflicting record ' + key)
            seen[key] = (run, script)
    return seen


def run_one(pair):
    row, script = pair
    env = dict(os.environ)
    for name in ('PYTHONOPTIMIZE', 'NODE_OPTIONS', 'NODE_PATH'):
        env.pop(name, None)
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    command = ['node'] if script.suffix == '.js' else [sys.executable, '-B', '-X', 'utf8']
    stdin = row['invoke'] == 'stdin'
    command.append('-' if stdin else script.name)
    print('Running', row['id'], script.name, flush=True)
    r = subprocess.run(command, cwd=script.parent, env=env,
                       input=script.read_bytes() if stdin else None,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode:
        sys.stderr.buffer.write(r.stderr)
        raise SystemExit('Execution failed for ' + row['id'])
    digest = sha(r.stdout.replace(b'\r\n', b'\n'))
    check(digest == row['stdout_sha256'], 'Unexpected stdout for ' + row['id'] + ' (' + digest + ')')
    print('Matched', row['id'], flush=True)



def supplementary():
    entries = [BASE] if (BASE / 'ENTRY.json').is_file() else sorted((BASE / 'entries').iterdir())
    found = {}
    for entry in entries:
        catalog = entry / 'supplementary.json'
        if not catalog.is_file():
            continue
        for key, item in data(catalog).items():
            script = entry / item['script']
            expected = entry / item['expected']
            check(script.parent == entry and expected.parent == entry, 'Invalid local path')
            check(script.resolve().is_relative_to(BASE) and expected.resolve().is_relative_to(BASE), 'Outside entry')
            identity = (sha(script.read_bytes()), sha(expected.read_bytes()))
            check(key not in found or found[key][0] == identity, 'Conflicting supplementary program ' + key)
            found[key] = (identity, script, expected)
    return found


def execute_supplementary(key, test):
    _, script, expected = test
    print('Running', key, flush=True)
    result = subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', script.name],
                            cwd=script.parent, stdout=subprocess.PIPE, check=True)
    check(result.stdout.replace(b'\r\n', b'\n') == expected.read_bytes().replace(b'\r\n', b'\n'),
          'Different output for ' + key)
    print('Matched', key, flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--list', action='store_true', help='show local checks')
    ap.add_argument('--run', nargs='+', default=[], help='check identifiers or all')
    ap.add_argument('--supplementary', nargs='+', default=[], help='supplementary names or all')
    opt = ap.parse_args()
    hashes()
    tests = jobs()
    print('Unique programs', len(tests))
    extra = supplementary()
    print('Supplementary programs', len(extra))
    if opt.list:
        for key in sorted(extra):
            print(key, '(supplementary)')
        for key, (item, _) in sorted(tests.items()):
            print(key, item['title'])
    if opt.supplementary:
        names = sorted(extra) if opt.supplementary == ['all'] else opt.supplementary
        for key in names:
            check(key in extra, 'Unknown supplementary program ' + key)
            execute_supplementary(key, extra[key])
    if opt.run:
        selected = sorted(tests) if opt.run == ['all'] else opt.run
        for key in selected:
            check(key in tests, 'Unknown check ' + key)
            run_one(tests[key])
        print('Completed', len(selected), 'programs.')


if __name__ == '__main__':
    main()
