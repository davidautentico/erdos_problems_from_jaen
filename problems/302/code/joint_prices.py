"""Arithmetic replay or complete reconstruction of the joint projections."""
import sys
import subprocess
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import zipfile
import rebuild
import frontier
import sweep
import joint_test
import joint_limit

TABLE=Path(__file__).with_suffix('.tsv')
G=rebuild.GRID
EXTERIOR=(Q('0.0001743788090915927106')+Q('0.0000069278581574980589')
         +Q('0.000058721198407')+Q('0.000000035718269919384439'))



def records(file):
    return [tuple(map(int,l.split())) for l in Path(file).read_bytes().splitlines()]


def integrate(rows, labels=('previous','single','joint')):
    previous=records(sweep.TABLE)
    assert len(rows)==len(previous)==len(rebuild.PS)
    rho=Q(1)
    totals=[0,0,0]
    for (p,*values),old,q in zip(rows,previous,rebuild.PS):
        assert p==old[0]==q and values[0]==old[2]
        assert len(values)==3 and min(values)>=0
        for k,v in enumerate(values):
            totals[k]+=rho*v/G
        rho*=Q(p-1,p)
    ext=EXTERIOR
    for tag,t in zip(labels,totals):
        print(tag,'internal floor',int(t*10**15),
              'upper ceiling',-((-(1-t-ext)*10**15)//1))
    # Allow one rounding unit per possible interval at every stage.
    error=Q(len(rows)*63000000,G)
    print(labels[2], 'over', labels[1], 'lower gain',(totals[2]-totals[1]-error)*10**15//1)
    print('gap ceiling',-((-(1-totals[2]-ext-Q('0.827495987423160'))*10**15)//1))


def replay(prices,stage,project,blocks,transfer,front,data,archive,cells,exchange=None,release=None,verifier=None,*,attribute=False,bands=None,carry=None,reverse=None,shared=None,removal=False):
    with TemporaryDirectory() as tmp:
        w=Path(tmp)
        with zipfile.ZipFile(archive) as z:
            path='finite/b390395.txt'
            raw=z.read('Erdos302-Supplement/'+path)
            assert sha256(raw).hexdigest()==frontier.PINS[path]
            (w/'exact').write_bytes(raw)
        with (w/'inputs').open('wb') as f:
            rebuild.generate(f,front,data,archive,cells)
        def run(name,args):
            with (w/name).open('wb') as out,(w/'inputs').open('rb') as inp:
                subprocess.run(args,check=True,stdin=inp,stdout=out)
        (w/'empty').touch()
        run('log',[prices,w/'costs',w/'events'])
        run('one',[stage,w/'empty',w/'a'])
        run('anchors',[project,w/'a',w/'costs',w/'exact'])
        args=[stage,w/'anchors',w/'b',w/'events',w/'exact']
        run('two',args)
        assert sweep.collect(w/'one',w/'two',w/'events',w/'log')==records(sweep.TABLE)
        assert joint_limit.compute(w/'b')==records(joint_limit.FILE)
        run('counts',[blocks,w/'blocks'])
        command=[transfer,w/'b',w/'costs',w/'exact',w/'blocks']
        if release:
            from rotation import project_and_check
            project_and_check(run,w,command,exchange,release,verifier)
            if carry:
                from carry import verify_full,ROWS,HERE
                verify_full(w,*carry)
                if reverse:
                    from reproject import run_pass
                    prior=run_pass(w,run,args,command,reverse)
                    if shared:
                        from shared_replay import reproduce
                        assert prior==records(HERE/'return.tsv')
                        return reproduce(w,run,command,reverse,shared,removal)
                    return prior
                run('audit',args+[w/'extended',ROWS,w/'prefix',w/'gaps'])
                run('propagated',args+[w/'extended',ROWS])
                assert len(records(w/'audit'))==128
                assert records(w/'audit')==records(w/'propagated')[:128]
                assert (w/'gaps').read_bytes()==(HERE/'gaps719.tsv').read_bytes()
                assert (w/'prefix').read_bytes()==(HERE/'prefix719.tsv').read_bytes()
                return records(w/'propagated')
            if bands:
                from crossings import verify_full
                plain,expanded=verify_full(w,*bands)
                run('combined',args+[w/'extended',plain,expanded])
                return records(w/'combined')
            if attribute:
                import attribution
                run('four',args+[w/'no_credit'])
                diff=attribution.differences(records(w/'four'))
                assert diff==records(attribution.TABLE)
                attribution.report(diff)
            run('three',args+[w/'extended'])
            return records(w/'three')
        if exchange:
            from exchange import validate
            files=[w/'delay',w/'trim',w/'plain']
            run('stats',[exchange,*files])
            run('extended',command+files)
            validate(files,records(w/'stats'),w/'extended')
            run('three',args+[w/'extended'])
            return records(w/'three')
        run('extended',command)
        joint_test.check_costs(w/'blocks')
        joint_test.envelope(w/'extended')
        run('three',args+[w/'extended'])
        return records(w/'three')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    joint_test.small()
    joint_limit.report(records(joint_limit.FILE))
    rows=records(TABLE)
    if sys.argv[1:]!=['--table']:
        assert rows==replay(*sys.argv[1:])
    integrate(rows)
