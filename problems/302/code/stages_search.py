"""Generate cuts or an integer decision tree for a chosen height and stage."""
import sys
import three_search as search
_,stem,mode,h,p=sys.argv
search.H=int(h)
search.edges,search.tri=search.instance(int(h),int(p))
if mode.isdigit():
    import three_tree_search
else:
    search.search(float('inf'))
