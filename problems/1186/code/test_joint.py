"""Small full-set cross-checks for the search, plus direct witness scans.

Build temporary, scaled variants of the C++ searches and replace their leaf
actions with collection of all represented words. Run with Python 3.10+ and
a C++17 compiler. This diagnostic never changes the production source.
"""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from hosts import check
from plateau import WORD184
from rare import hits

HERE = Path(__file__).parent


def replace(source, old, new):
    check(source.count(old) == 1)
    return source.replace(old, new)


def witnesses():
    proof = (HERE.parent / 'proofs' / 'joint.md').read_text()
    w = ''.join(proof.split('```text\n')[1].split('```')[0].split())
    check(w == '1'+WORD184)
    check(hits(w) == [(1, 9), (142, 9), (71, 27), (5, 44), (6, 44), (8, 44)])
    check(len(hits('0'+w)) == 8)
    print("Direct 185 and 186 witness scans passed", flush=True)


COLLECT = r"""
    void leaf(Word y) {
        unsigned w = 0, rev = 0;
        for (int i = 0; i < length; ++i) {
            unsigned c = ((i%2 == parity ? fixed : y) >> (i/2)) & 1;
            w |= c << i;
            rev = 2*rev+c;
        }
        for (auto v : {w,rev}) {
            found[v] = 1;
            found[v ^ ((1u << length)-1)] = 1;
        }
    }

"""

TEST = r"""
int main() {
    auto even = std::make_unique<Solver>(0);
    std::unique_ptr<Solver> odd;
    if (!next_length) odd = std::make_unique<Solver>(1);
    Word item;
    while (std::fread(&item,sizeof(item),1,stdin)==1) {
        Word x = item & 255;
        int q = item >> 8;
        if (next_length) next_case(*even,x,8,q);
        else {
            endpoints(*odd,x,8,q);
            for (int c : {0,1}) endpoints(*even,2*x+c,9,q+extra(x,8,c));
        }
    }
    unsigned count = 0;
    for (unsigned w=0; w<(1u<<length); ++w) {
        int hits = 0, internal[2]{};
        bool valid = true;
        for (int d=1; d<=4; ++d)
            for (int a=0; a+4*d<length; ++a) {
                unsigned v = w >> a;
                int j = 1;
                while (j <= 4 && ((v ^ (v >> (j*d))) & 1) == 0) ++j;
                if (j <= 4) continue;
                ++hits;
                if (d%2 == 0) ++internal[a%2];
                if (!next_length && (a < 2 || a+4*d >= length-2)) valid = false;
            }
        valid &= hits <= (next_length ? 7 : 5);
        valid &= std::min(internal[0], internal[1]) <= 2;
        require(valid == bool(found[w]));
        count += valid;
    }
    std::cout << length << " positions, verified all " << (1u<<length)
              << " words, " << count << " admissible\n";
}
"""


def small(directory):
    seeds = (HERE/'seeds.cpp').read_text()
    for before, after in [('split = 14', 'split = 6'), ('k == 90', 'k == 8'),
                          ('<< 90', '<< 8')]:
        seeds = replace(seeds, before, after)
    joint = (HERE/'joint.cpp').read_text().split('#ifndef JOINT_TEST')[0]
    for before, after in [('186 : 185', '22 : 21'), ('cap = 44', 'cap = 4'),
                          ('93 : 92+p', '11 : 10+p'), ('n < 92', 'n < 10'),
                          ('struct Solver {', 'unsigned char found[1<<length];\nstruct Solver {')]:
        joint = replace(joint, before, after)
    joint = joint[:joint.index('    void leaf')] + COLLECT + joint[joint.index('    void search'):] + TEST
    compiler = os.environ.get('CXX', 'c++')
    flags = ['-std=c++17', '-O3', '-pthread']
    for name, source, options in [('seeds', seeds, []), ('odd', joint, []),
                                  ('even', joint, ['-DNEXT_LENGTH'])]:
        cpp = directory/(name+'.cpp')
        exe = directory/name
        cpp.write_text(source)
        subprocess.run([compiler, *flags, *options, cpp, '-o', exe], check=True)
        if name == 'seeds':
            stream = subprocess.check_output([exe, '2'])
        else:
            subprocess.run([exe], input=stream, check=True)


if __name__ == '__main__':
    witnesses()
    with TemporaryDirectory() as temp:
        small(Path(temp))
