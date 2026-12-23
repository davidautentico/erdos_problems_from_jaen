"""Small joint price by direct enumeration of the new edges."""
import joint_test as jt


def check():
    levels=jt.layers(271)
    chosen={70}|{17*x for x in [9,6,12,4,3,2]}|{19*x for x in [9,8,12,6]}
    assert len(chosen)==11
    for h in range(266,272):
        a,b=[tuple(t for t in levels[p] if t[2]<=h) for p in (17,19)]
        assert all(chosen.intersection(t) for t in a+b)
        assert tuple(jt.rank(e) for e in (a,b,a+b))==(7,5,11)
        crossings=[t for p,e in [(17,a),(19,b)] for t in e if t[0]%p]
        assert len(crossings)==12
        vertices=[x for t in crossings for x in t]
        assert len(set(vertices))==35 and vertices.count(70)==2
    print('heights 266..271, separate 7+5, joint 11')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check()
