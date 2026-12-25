"""SmartBuild core: validation, area calculation, layout generation, evaluation. Internal unit: feet."""
import time
from ortools.sat.python import cp_model
from shapely.geometry import box

M = 3.28084
# type: (min side ft, target area sqft, zone 0=front 1=middle 2=back, category)
ROOMS = {
 "parking": (8, 160, 0, "parking"), "living": (9, 170, 0, "residential"),
 "drawing": (10, 150, 0, "residential"), "dining": (8, 100, 1, "residential"),
 "kitchen": (6, 80, 1, "residential"), "master_bedroom": (10, 160, 2, "residential"),
 "bedroom": (9, 120, 2, "residential"), "attached_bathroom": (5, 40, 2, "wet"),
 "bathroom": (5, 40, 1, "wet"), "toilet": (4, 24, 1, "wet"), "store": (5, 40, 2, "service"),
 "utility": (4, 35, 2, "service"), "balcony": (4, 50, 0, "open"), "open_space": (6, 80, 2, "open"),
 "shop": (9, 180, 0, "commercial"), "office": (9, 140, 1, "commercial"),
 "reception": (8, 100, 0, "commercial"), "waiting": (8, 100, 0, "commercial"),
 "conference": (10, 180, 2, "commercial"), "manager_cabin": (8, 100, 2, "commercial"),
 "workstations": (9, 200, 1, "commercial"), "washroom": (5, 35, 2, "wet"),
 "staircase": (7, 100, 2, "stair"),
}
DEFAULTS = {"unit": "feet", "road": "South", "front": 3, "rear": 3, "left": 0, "right": 0,
            "max_coverage": 0.80, "max_far": 3.0, "building": "residential", "sizes": {}}

class Infeasible(ValueError):
    pass

def prepare(cfg):
    """Validate input and compute the buildable rectangle."""
    missing = [k for k in ("length", "width", "floors") if not cfg.get(k)]
    if missing:
        raise Infeasible(f"Missing input: {', '.join(missing)}")
    c = {**DEFAULTS, **cfg}
    if c["unit"] not in ("feet", "metres"):
        raise Infeasible("Unit must be 'feet' or 'metres'.")
    k = M if c["unit"] == "metres" else 1
    for key in ("length", "width", "front", "rear", "left", "right"):
        c[key] = float(c[key]) * k
        if c[key] < 0:
            raise Infeasible(f"{key} cannot be negative.")
    c["sizes"] = {t: (a * k, b * k) for t, (a, b) in c["sizes"].items()}
    W = c["width"] - c["left"] - c["right"]
    D = c["length"] - c["front"] - c["rear"]
    if W < 10 or D < 10:
        raise Infeasible(f"Buildable area {W:.1f} x {D:.1f} ft is too small. Reduce setbacks or use a larger plot.")
    plot = c["width"] * c["length"]
    D = min(D, plot * c["max_coverage"] / W)          # coverage limit
    if W * D * len(c["floors"]) > plot * c["max_far"] + 1e-6:
        raise Infeasible("Floor count exceeds the configured max_far. Remove a floor or change the limit.")
    for i, floor in enumerate(c["floors"]):
        for t, n in floor.items():
            if t not in ROOMS:
                raise Infeasible(f"Unknown room type: {t}")
            if not isinstance(n, int) or n < 0:
                raise Infeasible(f"Quantity of {t} must be a whole number, 0 or more.")
            if n and c["building"] == "residential" and ROOMS[t][3] == "commercial":
                raise Infeasible(f"'{t}' is commercial. Choose building type 'mixed' or 'commercial'.")
            if n and c["building"] == "commercial" and ROOMS[t][3] == "residential":
                raise Infeasible(f"'{t}' is residential. Choose building type 'mixed' or 'residential'.")
        if not any(floor.values()):
            raise Infeasible(f"Floor {i} has no rooms.")
        beds = floor.get("bedroom", 0) + floor.get("master_bedroom", 0)
        if floor.get("attached_bathroom", 0) > beds:
            raise Infeasible(f"Floor {i}: more attached bathrooms than bedrooms.")
        if i and floor.get("parking"):
            raise Infeasible("Parking is supported on the ground floor only.")
    c.update(W=W, D=D, plot_area=plot, k=k)
    return c

def _units(floor):
    """Rooms of one floor as groups; an attached bath travels with its bedroom."""
    names = [t for t, n in floor.items() if t != "staircase" for _ in range(n)]
    baths = names.count("attached_bathroom")
    units = []
    for t in sorted((n for n in names if n != "attached_bathroom"), key=lambda t: t != "master_bedroom"):
        if baths and t.endswith("bedroom"):
            units.append([t, "attached_bathroom"]); baths -= 1
        else:
            units.append([t])
    return units

def _need(t, colw, sizes):
    """(min depth, max depth) for a room in a column of width colw, or None."""
    side, area, *_ = ROOMS[t]
    if t in sizes:
        a, b = sizes[t]; side, area = min(a, b), a * b
        minimum = area
    else:
        minimum = 0.7 * area
    if colw + 1e-6 < side:
        return None
    lo = max(side, minimum / colw)
    return lo, max(lo, 1.4 * area / colw)

def _floor(c, floor, widths, cw, stair, weight):
    """Assign room groups to the left/right columns with CP-SAT, then stack them front to back."""
    W, D = widths, c["D"]
    units, sizes = _units(floor), c["sizes"]
    m = cp_model.CpModel()
    sides = [s for s in (0, 1) if W[s] > 0]
    x, load = {}, {s: [] for s in sides}
    for i, u in enumerate(units):
        for s in sides:
            needs = [_need(t, W[s], sizes) for t in u]
            if None in needs or ("parking" in u and s != sides[-1]):
                continue
            x[i, s] = m.NewBoolVar(f"x{i}_{s}")
            load[s].append((int(sum(n[0] for n in needs) * 10 + 1), x[i, s]))
        opts = [x[i, s] for s in sides if (i, s) in x]
        if not opts:
            return None
        m.AddExactlyOne(opts)
    used = []
    for s in sides:
        cap = int((D - (stair if s == 0 else 0)) * 10)
        total = sum(d * v for d, v in load[s])
        m.Add(total <= cap)
        u = m.NewIntVar(0, max(cap, 0), f"u{s}"); m.Add(u == total); used.append(u)
    peak = m.NewIntVar(0, int(D * 10), "peak")
    for u in used:
        m.Add(peak >= u)
    # balance columns; 'weight' pushes wet rooms to one side to create alternatives
    m.Minimize(10 * peak + weight * sum(v for (i, s), v in x.items() if s == 0 and ROOMS[units[i][0]][3] == "wet"))
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    solver.parameters.max_time_in_seconds = 5
    if solver.Solve(m) not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None
    rooms = []
    for s in sides:
        col = [units[i] for i in range(len(units)) if (i, s) in x and solver.Value(x[i, s])]
        col.sort(key=lambda u: (u[0] != "parking", ROOMS[u[0]][2], u[0] != "dining"))
        items = [(t, *_need(t, W[s], sizes)) for u in col for t in u]
        avail = D - (stair if s == 0 else 0)
        spare = avail - sum(i[1] for i in items)
        room_to_grow = sum(i[2] - i[1] for i in items)
        f = min(1, spare / room_to_grow) if room_to_grow > 0 else 0
        x0 = 0 if s == 0 else W[0] + cw
        y = 0
        for t, lo, hi in items:
            h = lo + (hi - lo) * f
            rooms.append({"name": t, "x": x0, "y": y, "w": W[s], "l": h}); y += h
        if s == 0 and stair:
            rooms.append({"name": "staircase", "x": 0, "y": D - stair, "w": W[0], "l": stair})
    return rooms

def evaluate(c, floors, cw):
    """Hard checks with Shapely plus a transparent 0-100 score."""
    W, D = c["W"], c["D"]
    boundary, corridor = box(0, 0, W, D).buffer(1e-6), None
    failed, room_area, zone, shape, pairs = [], 0, [], [], []
    stairs = set()
    for n, (req, fl) in enumerate(zip(c["floors"], floors)):
        rooms = fl["rooms"]
        polys = [box(r["x"], r["y"], r["x"] + r["w"], r["y"] + r["l"]) for r in rooms]
        corridor = box(*fl["corridor"])
        for i, (r, p) in enumerate(zip(rooms, polys)):
            if not boundary.contains(p): failed.append(f"Floor {n}: {r['name']} outside boundary")
            if p.distance(corridor) > 1e-6: failed.append(f"Floor {n}: {r['name']} has no corridor access")
            if p.intersection(corridor).area > 1e-6: failed.append(f"Floor {n}: {r['name']} blocks corridor")
            if any(p.intersection(q).area > 1e-6 for q in polys[i + 1:]): failed.append(f"Floor {n}: overlap at {r['name']}")
            room_area += p.area
            if r["name"] != "staircase":
                zone.append(1 - abs((r["y"] + r["l"] / 2) / D - ROOMS[r["name"]][2] / 2))
            shape.append(min(1, 2 * min(r["w"], r["l"]) / max(r["w"], r["l"])))
            if r["name"] == "staircase": stairs.add((round(r["x"], 2), round(r["y"], 2), round(r["w"], 2)))
        for t, q in req.items():
            if t != "staircase" and sum(r["name"] == t for r in rooms) != q:
                failed.append(f"Floor {n}: required {t} missing")
        names = {r["name"]: p for r, p in zip(rooms, polys)}
        if "kitchen" in names and "dining" in names:
            pairs.append(float(names["kitchen"].distance(names["dining"]) < 1e-6))
    if len(floors) > 1 and len(stairs) != 1:
        failed.append("Staircase is not aligned between floors")
    total = W * D * len(floors)
    breakdown = {
        "space_use (30)": round(30 * room_area / total, 1),
        "zoning (25)": round(25 * sum(zone) / max(len(zone), 1), 1),
        "room_shape (25)": round(25 * sum(shape) / max(len(shape), 1), 1),
        "adjacency (20)": round(20 * (sum(pairs) / len(pairs) if pairs else 1), 1),
    }
    return {"valid": not failed, "failed": failed, "score": round(sum(breakdown.values()), 1),
            "breakdown": breakdown, "utilization_pct": round(100 * room_area / total, 1)}

def area_report(c, layout):
    k2 = c["k"] ** 2
    fp = c["W"] * c["D"]
    rep = {"unit": "sq " + ("m" if c["unit"] == "metres" else "ft"), "plot": c["plot_area"] / k2,
           "footprint": fp / k2, "setback_and_open": (c["plot_area"] - fp) / k2,
           "max_permissible_floor_area": c["plot_area"] * c["max_far"] / k2, "floors": []}
    for fl in layout["floors"]:
        by = {}
        for r in fl["rooms"]:
            key = {"staircase": "staircase", "parking": "parking"}.get(r["name"], "rooms")
            by[key] = by.get(key, 0) + r["w"] * r["l"]
        x0, y0, x1, y1 = fl["corridor"]
        by["circulation"] = (x1 - x0) * (y1 - y0)
        by["unallocated"] = max(0, fp - sum(by.values()))
        rep["floors"].append({a: round(b / k2, 1) for a, b in by.items()})
    return rep

def generate(cfg, top=3):
    start = time.perf_counter()
    c = prepare(cfg)
    cw = 4 if c["building"] != "residential" else 3
    stair = 10 if len(c["floors"]) > 1 or any(f.get("staircase") for f in c["floors"]) else 0
    free = c["W"] - cw
    found, seen = [], set()
    for ratio in (0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 1.0):
        widths = (free * ratio, free * (1 - ratio))
        if stair and widths[0] < ROOMS["staircase"][0]:
            continue
        for weight in (0, 50, -50):
            floors = []
            for f in c["floors"]:
                rooms = _floor(c, f, widths, cw, stair, weight)
                if rooms is None:
                    break
                floors.append({"rooms": rooms, "corridor": (widths[0], 0, widths[0] + cw, c["D"])})
            if len(floors) != len(c["floors"]):
                continue
            sig = str([[(r["name"], round(r["x"]), round(r["y"]), round(r["w"])) for r in f["rooms"]] for f in floors])
            ev = evaluate(c, floors, cw)
            if sig not in seen and ev["valid"]:
                seen.add(sig); found.append({"floors": floors, **ev})
    if not found:
        need = [sum(0.7 * ROOMS[t][1] * n for t, n in f.items()) for f in c["floors"]]
        raise Infeasible(
            f"No feasible layout. Buildable area per floor is {c['W'] * c['D']:.0f} sqft; rooms need at least "
            f"about {', '.join(f'{a:.0f}' for a in need)} sqft per floor plus corridor/stair. "
            "Reduce rooms, move some to another floor, reduce setbacks, or use a larger plot.")
    found.sort(key=lambda l: -l["score"])
    for l in found[:top]:
        l["report"] = area_report(c, l)
    return c, found[:top], round(time.perf_counter() - start, 2)
