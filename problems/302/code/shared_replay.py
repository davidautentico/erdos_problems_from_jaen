"""Combine earlier anchors and shared-product projections at the same grid."""
from pathlib import Path
import joint_prices as jp
import reproject
from carry import HERE,PS,weights,G,X,UNIT,ceil
from fractions import Fraction as Q
import shared_check
from tempfile import TemporaryDirectory
import sys


def merge(files,dest):
    points={}
    for file in files:
        for p,h,v,_ in jp.records(file):
            points[p,h]=max(points.get((p,h),0),v)
    with Path(dest).open('w') as f:
        for p,h in sorted(points):
            print(p,h,points[p,h],0,file=f)


def compare(file):
    old=jp.records(HERE/'return.tsv')
    rows=jp.records(file)
    assert len(rows)==len(old)==len(PS)
    combined=[]
    for p,(a,b,c),(q,u,v),(_,base,_) in zip(PS,old,rows,jp.records(HERE/'propagated.tsv')):
        assert a==q==p and u==b
        combined.append((p,base,c,v))
    jp.integrate(combined,('reference','paired','shared'))


def check_fixed(path,prices):
    from array import array
    from collections import defaultdict
    grid=list(jp.joint_test.grid())
    ranks=array('i')
    with Path(path).open('rb') as f:
        ranks.fromfile(f,len(grid)*len(PS))
    offers=defaultdict(list)
    for p,q,h,n in jp.records(prices):
        offers[p,q].append((h,n))
    count=0
    for (p,q),entries in offers.items():
        a=(PS.index(p)-1)*len(grid)
        b=PS.index(q)*len(grid)
        peak=0
        k=0
        for h,n in sorted(entries):
            while grid[k]<=h:
                peak=max(peak,ranks[b+k]-ranks[a+k])
                k+=1
            assert peak<=n
        count+=k
    assert (len(offers),count)==(406,2451887)


def reproduce(w,run,command,reverse,audit,removal=False):
    _,envelope,forward,_=reverse
    with (HERE/'shared.tsv').open('rb') as f:
        import subprocess
        subprocess.run([audit,w/'new'],stdin=f,check=True)
    shared_check.check(HERE/'shared.tsv',w/'offers')
    cmd=command[:1]+[w/'new']+command[2:]+[w/k for k in
         ['delay','trim','plain','rotated','immediate','local','pairs']]+['0']
    for label,price,table in [('optimistic','ideal','shared_limit.tsv'),
                              ('witness',w/'offers','shared_gain.tsv')]:
        run(label,cmd+[price])
        run('bound',[envelope,w/'new',w/label])
        assert jp.records(w/'bound')==jp.records(HERE/table)
    assert jp.records(w/'witness')==jp.records(HERE/'shared_anchors.tsv')
    merge([w/'projected',w/'witness'],w/'merged')
    run('improved',[forward,w/'trace',HERE/'carry.tsv',w/'merged',w/'shared','3'])
    run('again',[cmd[0],w/'shared',*cmd[2:],w/'offers'])
    assert not (w/'again').stat().st_size
    check_fixed(w/'shared',w/'offers')
    run('prior_arcs',[reverse[3],w/'shared',*cmd[2:-1]])
    assert len(jp.records(w/'prior_arcs'))==1314
    if removal:
        assert jp.records(w/'improved')==jp.records(HERE/'shared_return.tsv')
        from removal_replay import extend
        result=extend(w,run,[cmd[0],w/'shared',*cmd[2:]],envelope,forward)
        if removal in ('minimum','backward','p89','p127','blocks','lost','runs','three','stages'):
            from minimum_replay import extend as replay_minimum
            return replay_minimum(w,run,forward,[cmd[0],w/'sample_net',*cmd[2:],w/'offers',w/'discounts'],backward=False if removal=='minimum' else removal)
        return result
    return jp.records(w/'improved')


def bound():
    actual=reproject.estimates(jp.records(HERE/'shared_gain.tsv'))
    ideal=reproject.estimates(jp.records(HERE/'shared_limit.tsv'))
    assert actual[1]==(8176,22,22133,169114447388)
    assert ideal[1]==(20465,195,223590,461870354031)
    old=jp.records(HERE/'return.tsv')
    mass=sum(weights[p]*v/G for p,_,v in old)
    floor=(1-jp.EXTERIOR-mass-Q(len(PS)*X,G))*UNIT//1-ideal[1][-1]
    print('one-pass method floor',floor)
    assert floor>827495987423160


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    with TemporaryDirectory() as tmp:
        shared_check.check(HERE/'shared.tsv',Path(tmp)/'offers')
    bound()
    out=HERE/'shared_return.tsv'
    if sys.argv[1:]!=['--table']:
        assert len(sys.argv)==20
        assert jp.replay(*sys.argv[8:],carry=sys.argv[1:3],reverse=sys.argv[3:7],
                         shared=sys.argv[7])==jp.records(out)
    compare(out)
