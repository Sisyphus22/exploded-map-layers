"""Turn an OpenStreetMap .osm file into the compact layer format the app uses.
Same rules as classify() in the app."""
import sys, json, math
import xml.etree.ElementTree as ET

MAJOR = {"motorway", "trunk", "primary", "secondary", "motorway_link", "trunk_link", "primary_link", "secondary_link"}
MINOR = {"tertiary", "tertiary_link", "residential", "unclassified", "living_street", "service", "pedestrian", "road"}
PATH = {"footway", "path", "cycleway", "steps", "bridleway"}
RAIL = {"rail", "light_rail", "tram", "subway", "narrow_gauge", "monorail"}
WATERL = {"river", "stream", "canal", "drain", "ditch"}
GREEN_LU = {"grass", "forest", "meadow", "recreation_ground", "village_green", "orchard", "vineyard", "cemetery", "allotments"}
GREEN_LEI = {"park", "garden", "playground", "pitch", "nature_reserve", "golf_course", "common"}
GREEN_NAT = {"wood", "scrub", "grassland", "heath"}
LU = {"residential": "res", "commercial": "com", "retail": "com", "industrial": "ind", "railway": "ind",
      "education": "civ", "institutional": "civ", "religious": "civ", "military": "ind", "construction": "ind"}
AMEN = {"school": "civ", "university": "civ", "college": "civ", "hospital": "civ", "kindergarten": "civ"}


def classify(t, closed):
    """returns (layer, kind) where kind: 'a' area or 'l' line, or None"""
    if t.get("building") and t.get("building") != "no" and closed:
        return "bld", "a"
    h = t.get("highway")
    if h in MAJOR: return "road", "l"
    if h in MINOR: return "street", "l"
    if h in PATH: return "path", "l"
    r = t.get("railway")
    if r in RAIL and t.get("tunnel") not in ("yes",) and r != "subway": return "rail", "l"
    w = t.get("waterway")
    if w in WATERL and t.get("tunnel") not in ("yes", "culvert"): return "water", "l"
    if closed and (t.get("natural") == "water" or w == "riverbank" or t.get("landuse") in ("reservoir", "basin")): return "water", "a"
    if closed and (t.get("landuse") in GREEN_LU or t.get("leisure") in GREEN_LEI or t.get("natural") in GREEN_NAT):
        return "green", "a"
    if closed and t.get("landuse") in LU: return "lu:" + LU[t["landuse"]], "a"
    if closed and t.get("amenity") in AMEN: return "lu:" + AMEN[t["amenity"]], "a"
    return None


def rdp(pts, eps):
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy) or 1e-9
    dm, ix = 0, 0
    for i in range(1, len(pts) - 1):
        d = abs(dy * pts[i][0] - dx * pts[i][1] + b[0] * a[1] - b[1] * a[0]) / n
        if d > dm: dm, ix = d, i
    if dm > eps: return rdp(pts[:ix + 1], eps)[:-1] + rdp(pts[ix:], eps)
    return [a, b]


def main(src, dst):
    root = ET.parse(src).getroot()
    bd = root.find("bounds")
    s, w, n, e = (float(bd.get(k)) for k in ("minlat", "minlon", "maxlat", "maxlon"))
    lat0, lon0 = (s + n) / 2, (w + e) / 2
    kx = 111320 * math.cos(math.radians(lat0)); ky = 110540
    P = lambda lon, lat: ((lon - lon0) * kx, (lat0 - lat) * ky)
    nodes = {nd.get("id"): (float(nd.get("lon")), float(nd.get("lat"))) for nd in root.iter("node")}
    ways = {}
    for wy in root.iter("way"):
        refs = [r.get("ref") for r in wy.iter("nd")]
        tags = {t.get("k"): t.get("v") for t in wy.iter("tag")}
        ways[wy.get("id")] = (refs, tags)
    feats = []
    used_rel = set()

    def add(refs, tags, force_area=False):
        pts = [nodes[r] for r in refs if r in nodes]
        if len(pts) < 2: return
        closed = refs[0] == refs[-1] or force_area
        c = classify(tags, closed)
        if not c: return
        xy = [P(*p) for p in pts]
        if c[1] == "a":
            if xy[0] == xy[-1]: xy = xy[:-1]
            h = len(xy) // 2
            xy = rdp(xy[:h + 1], 0.6)[:-1] + rdp(xy[h:] + [xy[0]], 0.6)[:-1]
        else:
            xy = rdp(xy, 0.6)
        if c[1] == "a" and len(xy) < 3: return
        flat = []
        for x, y in xy: flat += [round(x), round(y)]
        feats.append([c[0], c[1], flat])

    for rel in root.iter("relation"):
        tags = {t.get("k"): t.get("v") for t in rel.iter("tag")}
        if tags.get("type") != "multipolygon": continue
        for m in rel.iter("member"):
            if m.get("type") == "way" and m.get("role") in ("outer", "") and m.get("ref") in ways:
                refs, wt = ways[m.get("ref")]
                if refs and refs[0] == refs[-1]:
                    add(refs, tags, True)
    for wid, (refs, tags) in ways.items():
        if tags: add(refs, tags)
    half = [round((e - w) * kx / 2), round((n - s) * ky / 2)]
    out = {"name": "Sample: central Barcelona", "half": half, "f": feats}
    json.dump(out, open(dst, "w"), separators=(",", ":"))
    from collections import Counter
    print(Counter(f[0] for f in feats), half, file=sys.stderr)


main(sys.argv[1], sys.argv[2])
