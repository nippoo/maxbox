"""Magnetoquasistatic reciprocal coupling of the ScillyBox loop to a phone proxy.

Distances are metres internally. The ground is a finite perfect-conductor sheet
discretized into closed rectangular cells. Shared edges carry the difference
of adjacent mesh currents. Python standard library; Accelerate solves on macOS.
"""
import csv
import ctypes
import math
from functools import lru_cache
from pathlib import Path

MU_FACTOR = 1e-7  # mu0 / (4 pi)
OUTPUT = Path(__file__).with_name('NFC_coupling.csv')


def poly_segments(points):
    segments = []
    for a, b in zip(points, points[1:] + points[:1]):
        delta = tuple(y - x for x, y in zip(a, b))
        mid = tuple((x + y) / 2 for x, y in zip(a, b))
        segments.append((mid, delta))
    return segments


def coil(radius, z, tilt=0, xoffset=0):
    points = []
    for i in range(96):
        angle = 2 * math.pi * i / 96
        x = radius * math.cos(angle)
        points.append((xoffset + x * math.cos(tilt), radius * math.sin(angle),
                       z + x * math.sin(tilt)))
    return poly_segments(points)


def mutual(seg1, seg2):
    value = 0
    for (x,y,z), (dx,dy,dz) in seg1:
        for (u,v,w), (du,dv,dw) in seg2:
            value += (dx*du + dy*dv + dz*dw) / math.sqrt((x-u)**2 + (y-v)**2 + (z-w)**2)
    return MU_FACTOR * value


def solve(matrix, rhs):
    lib = ctypes.CDLL('/System/Library/Frameworks/Accelerate.framework/Accelerate')
    n = ctypes.c_int(len(rhs))
    one = ctypes.c_int(1)
    info = ctypes.c_int()
    # Column-major and row-major arrays coincide for this symmetric matrix.
    a = (ctypes.c_double * (n.value**2))(*(x for row in matrix for x in row))
    b = (ctypes.c_double * n.value)(*rhs)
    pivots = (ctypes.c_int * n.value)()
    lib.dgesv_(ctypes.byref(n), ctypes.byref(one), a, ctypes.byref(n), pivots,
               b, ctypes.byref(n), ctypes.byref(info))
    if info.value:
        raise RuntimeError(f'Linear solver failed at pivot {info.value}')
    return list(b)


def simulate(nx, ny):
    dx, dy = .120/nx, .080/ny
    def copper(x,y):
        corner = math.hypot(max(abs(x)-.054,0),max(abs(y)-.034,0))
        return corner <= .006 and not (x < -.0478 and abs(y)<.020 or x>.051 and abs(y)<.0175)
    cells = [(i,j) for i in range(nx) for j in range(ny)
             if copper((i+.5)*dx-.060,(j+.5)*dy-.040)]
    # Local Neumann integral of two parallel segments, equal length.
    def parallel(length, along, across, smoothing):
        d = math.hypot(across, smoothing)
        def integral(s):
            return s*math.asinh(s/d)-math.hypot(s,d)
        return integral(along+length)+integral(along-length)-2*integral(along)

    @lru_cache(None)
    def cell_mutual(i,j):
        x,y = i*dx,j*dy
        a,b = .2235*dy,.2235*dx
        h = 2*parallel(dx,x,y,a)-parallel(dx,x,y+dy,a)-parallel(dx,x,y-dy,a)
        v = 2*parallel(dy,y,x,b)-parallel(dy,y,x+dx,b)-parallel(dy,y,x-dx,b)
        return MU_FACTOR*(h+v)

    def perimeter(i,j):
        x,y = -.060+i*dx,-.040+j*dy
        corners=[(x,y,0),(x+dx,y,0),(x+dx,y+dy,0),(x,y+dy,0)]
        pts=[]
        for a,b in zip(corners,corners[1:]+corners[:1]):
            pts.extend([tuple(u+(v-u)*q/4 for u,v in zip(a,b)) for q in range(4)])
        return poly_segments(pts)

    frames = [perimeter(i,j) for i,j in cells]
    source = []
    for turn in range(3):
        a,b,r=.038-turn*.0009,.030-turn*.0009,.006-turn*.0009
        points=[]
        for k,(cx,cy) in enumerate([(a-r,b-r),(-a+r,b-r),(-a+r,-b+r),(a-r,-b+r)]):
            for j in range(9):
                t=math.pi*(k/2+j/16)
                points.append((.006+cx+r*math.cos(t),cy+r*math.sin(t),.015))
        refined=[]
        for A,B in zip(points,points[1:]+points[:1]):
            n=max(1,math.ceil(math.dist(A,B)/.002))
            refined.extend([tuple(x+(y-x)*i/n for x,y in zip(A,B)) for i in range(n)])
        source.extend(poly_segments(refined))
    mat = [[cell_mutual(abs(i-k),abs(j-l)) for k,l in cells] for i,j in cells]
    rhs = [-mutual(source,cell) for cell in frames]
    image_currents = solve(mat,rhs)
    for distance in [.05,.075,.10]:
        for offset,tilt in [(0,0),(.025,30)]:
            # Illustrative single 30 mm diameter equivalent coil. No specific iPhone model.
            target = coil(.015,.015+distance,math.radians(tilt),offset+.006)
            direct = mutual(source,target)
            ground = sum(current*mutual(cell,target) for cell,current in zip(frames,image_currents))
            yield [nx,ny,round(1000*distance),round(1000*offset),tilt,round(direct*1e9,3),
                   round((direct+ground)*1e9,3),round(20*math.log10(abs((direct+ground)/direct)),2)]


if __name__=='__main__':
    with OUTPUT.open('w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(['mesh_x','mesh_y','gap_mm','offset_mm','tilt_deg','free_M_nH','with_plane_M_nH','plane_effect_dB'])
        for nx,ny in [(12,10),(24,20),(36,30)]:
            for row in simulate(nx,ny):
                writer.writerow(row)
