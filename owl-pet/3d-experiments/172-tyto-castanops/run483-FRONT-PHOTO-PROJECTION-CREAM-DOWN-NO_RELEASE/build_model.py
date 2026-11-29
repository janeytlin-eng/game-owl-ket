#!/usr/bin/env python3
"""Run483: silhouette-conditioned true 3D body, photo-projected face atlas and short mesoptile fibres."""
import argparse, hashlib, json, math
from pathlib import Path
import numpy as np, trimesh
from PIL import Image
from scipy.ndimage import binary_propagation, distance_transform_edt, gaussian_filter, gaussian_filter1d, zoom
from skimage.measure import marching_cubes

SEED = 483
RNG = np.random.default_rng(SEED)
CREAM = np.array([0.945, 0.914, 0.842], dtype=np.float32)

def clean_rgba(path):
    arr = np.asarray(Image.open(path).convert("RGBA")).copy()
    rgb = arr[:, :, :3].astype(np.float32) / 255.0
    alpha = arr[:, :, 3]
    lum = rgb[:, :, 0] * 0.2126 + rgb[:, :, 1] * 0.7152 + rgb[:, :, 2] * 0.0722
    dark = (lum < 0.14) & (alpha > 16)
    seeds = np.zeros(dark.shape, dtype=bool)
    seeds[0, :] = dark[0, :]; seeds[-1, :] = dark[-1, :]
    seeds[:, 0] = dark[:, 0]; seeds[:, -1] = dark[:, -1]
    border_background = binary_propagation(seeds, mask=dark)
    arr[:, :, 3][border_background] = 0
    return arr, int(border_background.sum())

def silhouette(path):
    arr, _ = clean_rgba(path)
    mask = arr[:, :, 3] > 16
    rows = np.where(mask.any(axis=1))[0]
    if len(rows) == 0:
        raise RuntimeError("empty source alpha")
    top = max(int(rows.min()), 20)
    bottom = min(int(rows.max()), 418)
    if bottom - top < 200:
        raise RuntimeError("silhouette crop too short")
    ids = np.arange(top, bottom + 1)
    left = np.zeros(len(ids), np.float32)
    right = left.copy()
    valid = []
    for i, y in enumerate(ids):
        xx = np.where(mask[y])[0]
        if len(xx) >= 3:
            left[i], right[i] = xx.min(), xx.max()
            valid.append(i)
    if len(valid) < 100:
        raise RuntimeError("too few silhouette rows")
    valid = np.asarray(valid)
    all_i = np.arange(len(ids))
    left = gaussian_filter1d(np.interp(all_i, valid, left[valid]), 5)
    right = gaussian_filter1d(np.interp(all_i, valid, right[valid]), 5)
    center = gaussian_filter1d((left + right) * 0.5, 7)
    half = gaussian_filter1d((right - left) * 0.5, 7)
    sx = 0.72 / max(float(half.max()), 1)
    sy = 1.58 / (bottom - top)
    ym = 0.86 - (ids - top) * sy
    order = np.argsort(ym)
    return {
        "y": ym[order].astype(np.float32),
        "w": np.maximum(half * sx, 0.002)[order].astype(np.float32),
        "cx": ((center - 256) * sx)[order].astype(np.float32),
        "crop": [top, bottom], "size": [int(arr.shape[1]), int(arr.shape[0])],
        "sx": float(sx), "sy": float(sy),
        "fraction": float(np.count_nonzero(mask) / mask.size),
        "sha": hashlib.sha256(Path(path).read_bytes()).hexdigest()
    }

def make_atlas(source, out):
    cleaned, removed = clean_rgba(source)
    Image.fromarray(cleaned, "RGBA").save(out / "source-clean.png")
    arr = cleaned.astype(np.float32) / 255.0
    rgb = arr[:, :, :3]
    alpha = arr[:, :, 3:4]
    distance = distance_transform_edt(cleaned[:, :, 3] > 16).astype(np.float32)
    edge = np.clip(distance / 10.0, 0.0, 1.0)
    edge = edge * edge * (3.0 - 2.0 * edge)
    alpha = alpha * edge[:, :, None]
    lum = rgb[:, :, 0:1] * 0.2126 + rgb[:, :, 1:2] * 0.7152 + rgb[:, :, 2:3] * 0.0722
    # Preserve dark eyes and the heart rim; lift only cream down and the face interior.
    lift = np.clip((lum - 0.16) / 0.66, 0, 1) * 0.43
    graded = np.clip(rgb * (1.0 - lift) + CREAM[None, None, :] * lift, 0, 1)
    composite = graded * alpha + CREAM[None, None, :] * (1.0 - alpha)
    left = Image.fromarray(np.uint8(np.clip(composite * 255, 0, 255)), "RGB")
    right_arr = np.zeros((512, 512, 3), np.uint8)
    right_arr[:, :] = np.uint8(CREAM * 255)
    atlas = Image.new("RGB", (1024, 512), tuple(int(x * 255) for x in CREAM))
    atlas.paste(left, (0, 0))
    atlas.paste(Image.fromarray(right_arr, "RGB"), (512, 0))
    atlas.save(out / "juvenile-atlas.png", optimize=True)
    return {"atlas": "juvenile-atlas.png", "size": [1024, 512], "front": "photo projection", "rear": "solid warm cream", "border_connected_dark_pixels_removed": removed, "edge_feather_width_px": 10}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--source", required=True)
    ap.add_argument("--attempt", type=int, default=1)
    a = ap.parse_args()
    global RNG
    seed = SEED + max(0, a.attempt - 1)
    RNG = np.random.default_rng(seed)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    s = silhouette(a.source)
    atlas = make_atlas(a.source, out)

    nx, ny, nz = 144, 164, 120
    xmin, xmax, ymin, ymax, zmin, zmax = -0.82, 0.82, -0.84, 0.96, -0.68, 0.68
    xs = np.linspace(xmin, xmax, nx, dtype=np.float32)
    ys = np.linspace(ymin, ymax, ny, dtype=np.float32)
    zs = np.linspace(zmin, zmax, nz, dtype=np.float32)
    py0, py1 = float(s["y"][0]), float(s["y"][-1])
    t = np.clip((ys - py0) / (py1 - py0), 0, 1)
    taper = np.sqrt(np.maximum(np.sin(np.pi * t), 0))
    wy = np.maximum(np.interp(ys, s["y"], s["w"], left=0.002, right=0.002) * taper, 0.002).astype(np.float32)
    head_factor = 1.0 + 0.045 * np.exp(-((ys - 0.42) / 0.22) ** 2)
    neck_factor = 1.0 - 0.035 * np.exp(-((ys - 0.08) / 0.12) ** 2)
    wy *= (head_factor * neck_factor).astype(np.float32)
    cy = np.interp(ys, s["y"], s["cx"], left=0, right=0).astype(np.float32)
    # Slightly shallower than Run482, with a fuller head and a less spherical lower body.
    depth_factor = 0.61 + 0.07 * np.exp(-((ys - 0.20) / 0.27) ** 2) - 0.035 * np.exp(-((ys + 0.30) / 0.25) ** 2)
    depth = np.maximum(wy * depth_factor, 0.002).astype(np.float32)
    X, Y, Z = xs[:, None, None], ys[None, :, None], zs[None, None, :]
    W, D, C = wy[None, :, None], depth[None, :, None], cy[None, :, None]
    radial = np.sqrt(((X - C) / W) ** 2 + (Z / D) ** 2)
    field = ((radial - 1) * np.minimum(W, D)).astype(np.float32)
    vertical = np.maximum(py0 - Y, Y - py1).astype(np.float32)
    field = np.maximum(field, vertical)

    # Soft-union folded wing/shoulder lobes into the same watertight SDF body.
    def smooth_min(a, b, k):
        h = np.clip(0.5 + 0.5 * (b - a) / k, 0.0, 1.0)
        return b * (1.0 - h) + a * h - k * h * (1.0 - h)

    for sign in (-1.0, 1.0):
        qwing = np.sqrt(((X - sign * 0.52) / 0.24) ** 2 +
                        ((Y + 0.10) / 0.40) ** 2 +
                        ((Z - 0.015) / 0.26) ** 2)
        wing_sdf = (qwing - 1.0) * 0.24
        field = smooth_min(field, wing_sdf.astype(np.float32), 0.10)

    # Shallow relief is sculpted into the front surface, not added as a flat face card.
    xn = X / 0.43
    yn = (Y - 0.37) / 0.43
    hq = xn * xn + yn * yn - 1.0
    heart_f = hq ** 3 - xn * xn * yn ** 3
    heart_gx = 6.0 * xn * hq ** 2 - 2.0 * xn * yn ** 3
    heart_gy = 6.0 * yn * hq ** 2 - 3.0 * xn * xn * yn ** 2
    heart_dist = heart_f / np.maximum(np.sqrt((heart_gx / 0.43) ** 2 + (heart_gy / 0.43) ** 2), 1e-4)
    heart_fill = np.clip((0.045 - heart_dist) / 0.09, 0.0, 1.0)
    heart_rim = np.exp(-((heart_dist / 0.018) ** 2))
    front_surface = np.exp(-(((Z + D) / 0.055) ** 2))
    eye_dents = 0.012 * (
        np.exp(-(((X - 0.18) / 0.046) ** 2) - (((Y - 0.42) / 0.052) ** 2)) +
        np.exp(-(((X + 0.18) / 0.046) ** 2) - (((Y - 0.42) / 0.052) ** 2))
    )
    bill_bump = 0.020 * np.exp(-((X / 0.045) ** 2) - (((Y - 0.25) / 0.070) ** 2))
    field += (eye_dents - 0.010 * heart_fill - 0.014 * heart_rim - bill_bump) * front_surface

    coarse = RNG.normal(0, 1, (22, 26, 20)).astype(np.float32)
    noise = zoom(coarse, (nx / 22, ny / 26, nz / 20), order=3)[:nx, :ny, :nz]
    noise = gaussian_filter(noise, (1.1, 1.25, 1.0))
    noise /= max(float(noise.std()), 1e-6)
    cap = np.clip((Y - py0) / 0.04, 0, 1) * np.clip((py1 - Y) / 0.04, 0, 1)
    field += (0.0016 * noise * np.clip(1 - np.abs(field) / 0.075, 0, 1) * cap).astype(np.float32)
    dx, dy, dz = xs[1] - xs[0], ys[1] - ys[0], zs[1] - zs[0]
    v, f, _, _ = marching_cubes(field, 0, spacing=(dx, dy, dz), allow_degenerate=False)
    v = (v + np.array([xmin, ymin, zmin], np.float32)).astype(np.float32)
    f = f.astype(np.int32)
    rgba = np.tile(np.array([242, 232, 211, 255], np.uint8), (len(v), 1))
    body = trimesh.Trimesh(vertices=v, faces=f, vertex_colors=rgba, process=False)
    body.fix_normals()
    if not body.is_watertight:
        trimesh.repair.fill_holes(body)
    components = len(body.split(only_watertight=False))
    if not body.is_watertight or components != 1:
        raise RuntimeError(f"body topology failed: watertight={body.is_watertight}, components={components}")
    body.export(out / "sculpt-body.ply")

    # Sample the continuous body. Keep the source-photo face and eyes unobscured.
    probs = body.area_faces / max(float(body.area_faces.sum()), 1e-12)
    selected, normals = [], []
    wanted = 10000
    for _ in range(24):
        if len(selected) >= wanted:
            break
        ids = RNG.choice(len(f), wanted * 2, replace=True, p=probs)
        tri = v[f[ids]]
        r1, r2 = np.sqrt(RNG.random(len(ids))), RNG.random(len(ids))
        pts = (1-r1)[:, None]*tri[:, 0] + (r1*(1-r2))[:, None]*tri[:, 1] + (r1*r2)[:, None]*tri[:, 2]
        ns = body.face_normals[ids]
        row = s["crop"][0] + (0.86 - pts[:, 1]) / s["sy"]
        center = np.interp(pts[:, 1], s["y"], s["cx"])
        col = 256 + (pts[:, 0] - center) / s["sx"]
        face_zone = (pts[:, 2] < -0.10) & (row > 132) & (row < 278) & (col > 145) & (col < 370)
        keep = ~face_zone
        for p, n in zip(pts[keep], ns[keep]):
            selected.append(p)
            normals.append(n)
            if len(selected) >= wanted:
                break
    if len(selected) < wanted:
        raise RuntimeError(f"only sampled {len(selected)} down fibres")

    # Dense short three-sided down cones: 7,500 tufts at three triangles each.
    hv, hf, hc = [], [], []
    sides = 3
    for p, n in zip(selected, normals):
        n = n / max(np.linalg.norm(n), 1e-8)
        down = np.array([0.0, -1.0, 0.0])
        tangent = down - np.dot(down, n) * n
        raw = RNG.normal(size=3)
        tangent += 0.08 * (raw - np.dot(raw, n) * n)
        direction = tangent * 0.92 + n * 0.22
        direction /= max(np.linalg.norm(direction), 1e-8)
        length = float(RNG.uniform(0.018, 0.026))
        width = float(RNG.uniform(0.0016, 0.0022))
        base = p + n * 0.001
        tip = p + direction * length + n * 0.001
        aa = np.cross(direction, n)
        if np.linalg.norm(aa) < 1e-6:
            aa = np.cross(direction, np.array([1.0, 0.0, 0.0]))
        aa /= max(np.linalg.norm(aa), 1e-8)
        bb = np.cross(direction, aa)
        start = len(hv)
        warm = float(RNG.uniform(-0.010, 0.010))
        for k in range(sides):
            ang = 2 * math.pi * k / sides
            pos = base + width * (math.cos(ang) * aa + math.sin(ang) * bb)
            hv.append(pos.tolist())
            shade = (0.970 + warm, 0.940 + warm * 0.72, 0.865 + warm * 0.55)
            hc.append([int(np.clip(c * 255, 0, 255)) for c in shade] + [255])
        hv.append(tip.tolist())
        tip_shade = (0.986 + warm * 0.4, 0.958 + warm * 0.3, 0.900 + warm * 0.2)
        hc.append([int(np.clip(c * 255, 0, 255)) for c in tip_shade] + [255])
        for k in range(sides):
            hf.append([start + k, start + (k + 1) % sides, start + sides])
    hair = trimesh.Trimesh(vertices=np.asarray(hv, np.float32), faces=np.asarray(hf, np.int32), vertex_colors=np.asarray(hc, np.uint8), process=False)
    hair.fix_normals()
    hair.export(out / "soft-down-groom.ply")

    projection = {"sx":s["sx"],"sy":s["sy"],"top":s["crop"][0],"y0":0.86,"center_y":s["y"].tolist(),"center_x":s["cx"].tolist(),"atlas":atlas}
    (out / "projection.json").write_text(json.dumps(projection, indent=2))
    stats = {
        "run":483,"attempt":a.attempt,"method":"alpha silhouette loft + front photo projection on UV-mapped continuous 3D body + 3000 short curved 3-sided down fibres",
        "provider":"local CPU / Blender / NumPy / SciPy / scikit-image / Pillow; no paid endpoint",
        "seed":seed,"source_sha256":s["sha"],"source_size":s["size"],"source_crop_rows":s["crop"],
        "source_foreground_fraction":s["fraction"],"depth_profile":"0.61 base, fuller head 0.68 with integrated SDF wing/shoulder lobes",
        "front_relief":"heart disc, recessed eyes and raised bill sculpted into continuous SDF surface",
        "photo_texture_atlas":atlas,"down_strands":len(selected),"down_sides":sides,"down_geometry":"dense short tapered three-sided cones",
        "body_vertices":len(body.vertices),"body_triangles":len(body.faces),"body_watertight":bool(body.is_watertight),
        "body_components":components,"body_winding_consistent":bool(body.is_winding_consistent),
        "down_vertices":len(hair.vertices),"down_triangles":len(hair.faces),"release":"ART_UNAPPROVED_NO_RELEASE"
    }
    (out / "sculpt-stats.json").write_text(json.dumps(stats, indent=2))
    print(json.dumps(stats, indent=2))

if __name__ == "__main__":
    main()
