"""Força bruta independente do CP-SAT para o quarto_solteiro (qualquer perfil): posições em múltiplos de STEP, todos os
giros, regras 1-5, 7 e 9 reescritas aqui, alcance pela `reachable`. Uso: brute_spec.py perfil W D [STEP].
Imprime o número de arranjos válidos com alcance (para no primeiro se o 5.º argumento for 'any')."""
import sys
from pygridplan.model.furniture import load_furniture, set_spec
from pygridplan.model.plan import Rect
from pygridplan.validation.furniture import Placed, reachable, DOOR_ZONE, _glue, _angle

prof, W, D = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
STEP = int(sys.argv[4]) if len(sys.argv) > 4 else 50
ANY = len(sys.argv) > 5 and sys.argv[5] == "any"
spec = set_spec("quarto_solteiro", prof, load_furniture())
bed, cm, arm = spec.items
assert (bed.id, cm.id, arm.id) == ("cama_solteiro", "criado_mudo", "armario_solteiro")

def body(w, d, r, t):
    if r == 0: return (t, t + w, 0, d)
    if r == 180: return (t, t + w, D - d, D)
    if r == 90: return (W - d, W, t, t + w)
    return (0, d, t, t + w)
def placements(w, d):
    for r in (0, 90, 180, 270):
        along = W if r in (0, 180) else D
        for t in range(0, along - w + 1, STEP):
            yield r, body(w, d, r, t)
inside = lambda z: 0 <= z[0] and z[1] <= W and 0 <= z[2] and z[3] <= D
ov = lambda a, b: a[0] < b[1] and b[0] < a[1] and a[2] < b[3] and b[2] < a[3]
zone = lambda b, side, r, depth: _glue(*b, _angle(side, r), depth)
R = lambda t: Rect(x=t[0], y=t[2], w=t[1] - t[0], h=t[3] - t[2])
front = lambda item: dict(item.zones).get("front", 0)

def free_ok(bodies):
    for f in spec.free_zones:
        if not any(not any(ov((x, x + fw, y, y + fd), b) for b in bodies)
                   for fw, fd in {(f.w, f.d), (f.d, f.w)}
                   for x in range(0, W - fw + 1, STEP) for y in range(0, D - fd + 1, STEP)):
            return False
    return True

found = 0
beds = [(r, b, z) for r, b in placements(bed.w, bed.d) for side in ("left", "right")
        for z in [zone(b, side, r, bed.side_zone)] if inside(z)]
for rb, bb, bz in beds:
    for rn, nb in placements(cm.w, cm.d):
        if ov(nb, bb): continue
        nz = zone(nb, "front", rn, front(cm)) if front(cm) else None
        if nz and (not inside(nz) or ov(nz, bb)): continue
        if ov(nb, bz) and rn != rb: continue  # regra 7
        for ra, ab in placements(arm.w, arm.d):
            if ov(ab, bb) or ov(ab, nb) or ov(ab, bz) or (nz and ov(ab, nz)): continue
            az = zone(ab, "front", ra, front(arm))
            if not inside(az) or ov(az, bb) or ov(az, nb): continue
            for rd, db in placements(spec.door_width, spec.door_depth):
                if ov(db, bb) or ov(db, nb) or ov(db, ab): continue
                zs_n = (R(nz),) if nz else ()
                placed = (Placed("cama", R(bb), rb, (R(bz),)), Placed("cm", R(nb), rn, zs_n),
                          Placed("arm", R(ab), ra, (R(az),)), Placed(DOOR_ZONE, R(db), rd, ()))
                if reachable(W, D, placed, R(db), spec.circulation) and free_ok((bb, nb, ab)):
                    found += 1
                    if ANY:
                        print(found); sys.exit()
print(found)
