"""Compare two native seeds.cpp outputs on the same machine, ignoring order."""
from hashlib import sha256
from pathlib import Path
import struct
import sys


def records(path):
    data = Path(path).read_bytes()
    if len(data) != 16 * (55944 + 522304 + 3383987):
        raise ValueError('Wrong seed file length')
    return sorted(int.from_bytes(b, sys.byteorder) for b, in struct.iter_unpack('16s', data))


def compare(saved, fresh):
    a, b = records(saved), records(fresh)
    if a != b or any(x == y for x, y in zip(a, a[1:])):
        raise ValueError('Different seed lists or duplicate records')
    h = sha256()
    for rec in b:
        h.update(rec.to_bytes(16, 'little'))
    print(len(a), 'distinct records, exact match after numeric sorting')
    print(h.hexdigest(), 'sorted 16-byte seed records')


if __name__ == '__main__':
    compare(*sys.argv[1:])
