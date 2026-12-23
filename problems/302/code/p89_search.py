"""Optional weighted search, in four shards. Uses the previous binary profile."""
from backward_search import certificate, grid, layers, PS, np, sys


if __name__=='__main__':
    g=grid()
    U=np.memmap(sys.argv[1],'i',mode='r').reshape(len(PS),len(g))
    E=layers(4095)
    heights=[min(t for t in g if t>=h) for h in range(2048,4096,128)]+[4095]
    for h in heights[int(sys.argv[2])::4]:
        edges={p:[t for t in row if t[2]<=h] for p,row in E.items()}
        for p in (29,37,41,43,47,53,59,61,67,71):
            i=PS.index(p)
            certificate(i,PS.index(89),h,U,g,edges,independent=True)
