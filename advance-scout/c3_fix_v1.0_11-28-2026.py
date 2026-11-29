# C3 k=3 recheck: slice area of 3 disks found exactly as polygon-of-arcs via Green's theorem, integrated in z.
import mpmath as mp
mp.mp.dps = 30
C = [mp.matrix([0,0]), mp.matrix([1,0]), mp.matrix([mp.mpf(1)/2, mp.sqrt(3)/2])]
G = (C[0]+C[1]+C[2])/3
def area(r):
    # region bounded by 3 arcs; vertex of arc pair (i,j) is the intersection point farther from centre k
    # by symmetry: area = 3 * (circular segment pieces). Use Green: sum over arcs of r^2/2*(dth) + cross terms.
    pts = []
    for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
        m = (C[i]+C[j])/2; dv = C[j]-C[i]; n = mp.matrix([-dv[1], dv[0]])
        h = mp.sqrt(r*r - mp.mpf(1)/4)
        p1, p2 = m + h*n, m - h*n
        # keep the one closer to centre k (inside disk k)
        pts.append(p1 if mp.norm(p1-C[k]) < mp.norm(p2-C[k]) else p2)
    # pts[0]=v01 (on arcs of disks 0 and 1), etc. Boundary arc of disk k runs between the two vertices not involving... vertex v_ij lies on disks i,j.
    # arc on disk 2 joins v12 and v20; disk 0 joins v20,v01; disk 1 joins v01,v12
    def seg(c, a, b):  # area via Green of arc from a to b on circle centre c (short arc)
        ta = mp.atan2(a[1]-c[1], a[0]-c[0]); tb = mp.atan2(b[1]-c[1], b[0]-c[0])
        dth = (tb - ta + mp.pi) % (2*mp.pi) - mp.pi
        # integral of (x dy - y dx)/2 along arc
        return (r*r*dth + c[0]*(b[1]-a[1]) - c[1]*(b[0]-a[0]))/2
    v01, v12, v20 = pts
    A = seg(C[0], v20, v01) + seg(C[1], v01, v12) + seg(C[2], v12, v20)
    return abs(A)
z0 = mp.sqrt(mp.mpf(2)/3)
V3 = 2*mp.quad(lambda z: area(mp.sqrt(1-z*z)), [0, z0/2, z0])
print("k=3 share of ball:", mp.nstr(V3/(4*mp.pi/3), 25))
print("check r=1 slice = Reuleaux (pi-sqrt3)/2:", mp.nstr(area(mp.mpf(1)),20), mp.nstr((mp.pi-mp.sqrt(3))/2,20))
f = mp.identify(V3/(4*mp.pi/3)); print("identify:", f)
