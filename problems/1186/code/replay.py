"""Timed shared-seed rerun of the two expensive checks. Standard library."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import platform
import subprocess
from tempfile import TemporaryDirectory
from time import monotonic

HERE = Path(__file__).resolve().parent


def report(*args):
    print(*args, flush=True)


def timed(name, *args, **kwargs):
    report(datetime.now(timezone.utc).isoformat(timespec='seconds'), name)
    start = monotonic()
    subprocess.run(args, check=True, **kwargs)
    report(name, 'exit 0, elapsed seconds', round(monotonic()-start, 3))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def run(work, workers, reuse):
    report(platform.system(), platform.machine(), 'workers', workers)
    report(subprocess.check_output(['c++', '--version'], text=True).splitlines()[0])
    for name in ('seeds.cpp', 'rare.cpp', 'joint.cpp', 'replay182.cpp'):
        report(digest(HERE/name), name)
    source = (HERE/'rare.cpp').read_text().split('int main(', 1)[0]
    (work/'combined.cpp').write_text(source+(HERE/'replay182.cpp').read_text())
    def build(src, target):
        subprocess.run(['c++', '-O3', '-std=c++17', '-pthread', src, '-o', work/target],
                       check=True)
    words = reuse or work/'words.bin'
    if not reuse:
        build(HERE/'seeds.cpp', 'generate')
        with words.open('wb') as out:
            timed('seeds', work/'generate', workers, stdout=out)
    else:
        report("Existing seed file, generation timed separately")
    report(words.stat().st_size, 'bytes')
    # Sorting removes dependence on worker scheduling. Use canonical little endian.
    import struct
    import sys
    h = sha256()
    data = words.read_bytes()
    for rec in sorted(int.from_bytes(b, sys.byteorder) for b, in struct.iter_unpack('16s', data)):
        h.update(rec.to_bytes(16, 'little'))
    report(h.hexdigest(), 'sorted 16-byte seed records')
    del data
    for target, src, reference in [('joint185', HERE/'joint.cpp', 'joint.txt'),
                                   ('rare182', work/'combined.cpp', 'rare-182.txt')]:
        build(src, target)
        output = work/(target+'.txt')
        with words.open('rb') as f, output.open('wb') as out:
            timed(target, work/target, workers, stdin=f, stdout=out)
        if output.read_bytes() != (HERE/reference).read_bytes():
            raise ValueError('Mismatch in '+target)
        report(output.read_text().rstrip())
        report(digest(output), 'matched', reference)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seeds', type=Path)
    parser.add_argument('--workers', default='7')
    args = parser.parse_args()
    with TemporaryDirectory() as name:
        run(Path(name), args.workers, args.seeds)
