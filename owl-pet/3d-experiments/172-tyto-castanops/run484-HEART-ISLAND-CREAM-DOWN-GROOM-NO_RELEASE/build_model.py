#!/usr/bin/env python3
"""Run484 attempt 4: softly capped juvenile silhouette, aligned heart face and cream down."""
import argparse, hashlib, json, math
from pathlib import Path
import numpy as np, trimesh
from PIL import Image
from scipy.ndimage import binary_propagation, distance_transform_edt, gaussian_filter, gaussian_filter1d, zoom
from skimage.measure import marching_cubes

SEED = 484
RNG = np.random.default_rng(SEED)
CREAM = np.array([0.965, 0.945, 0.885], dtype=np.float32)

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
    source_alpha = arr[:, :, 3]
    yy, xx = np.mgrid[0:arr.shape[0], 0:arr.shape[1]].astype(np.float32)

    # Keep only the actual heart-shaped facial disc from the reference.
    # The surrounding juvenile down is reconstructed as a continuous cream coat,
    # preventing dark side/background pixels from wrapping around the body.
    xn = (xx - 256.0) / 124.0
    yn = (164.0 - yy) / 108.0
    hq = xn * xn + yn * yn - 1.0
    heart_f = hq ** 3 - xn * xn * yn ** 3
    heart_gx = 6.0 * xn * hq ** 2 - 2.0 * xn * yn ** 3
    heart_gy = 6.0 * yn * hq ** 2 - 3.0 * xn * xn * yn ** 2
    heart_dist = heart_f / np.maximum(np.sqrt(heart_gx ** 2 + heart_gy ** 2), 1e-4)
    face_mask = np.clip((0.065 - heart_dist) / 0.12, 0.0, 1.0)
    face_mask = face_mask * face_mask * (3.0 - 2.0 * face_mask)
    alpha = source_alpha * face_mask  # source_alpha is already normalized to [0, 1]

    lum = rgb[:, :, 0] * 0.2126 + rgb[:, :, 1] * 0.7152 + rgb[:, :, 2] * 0.0722
    # The source cutout contains a dark background remnant in the upper-right
    # outside the facial rim. Remove only that corner; preserve both eyes and bill.
    dark_corner = (xx > 360) & (yy < 160)
    alpha[dark_corner] = 0.0
    dark_corner_pixels_removed = int(dark_corner.sum())
    # Lift pale facial down while retaining the dark heart rim, eyes and beak.
    lift = np.clip((lum - 0.18) / 0.62, 0.0, 1.0) * 0.42
    graded = np.clip(rgb * (1.0 - lift[:, :, None]) + CREAM[None, None, :] * lift[:, :, None], 0, 1)
    face_alpha_coverage = float(np.count_nonzero(alpha > 0.50) / alpha.size)
    if face_alpha_coverage < 0.015 or float(alpha.max()) < 0.95:
        raise RuntimeError(f"face atlas alpha unexpectedly empty: coverage={face_alpha_coverage:.5f}, max={float(alpha.max()):.4f}")
    composite = graded * alpha[:, :, None] + CREAM[None, None, :] * (1.0 - alpha[:, :, None])

    left = Image.fromarray(np.uint8(np.clip(composite * 255, 0, 255)), "RGB")
    right_arr = np.zeros((512, 512, 3), np.uint8)
    right_arr[:, :] = np.uint8(CREAM * 255)
    atlas = Image.new("RGB", (1024, 512), tuple(int(x * 255) for x in CREAM))
    atlas.paste(left, (0, 0))
    atlas.paste(Image.fromarray(right_arr, "RGB"), (512, 0))
    atlas.save(out / "juvenile-atlas.png", optimize=True)
    Image.fromarray(np.uint8(np.clip(face_mask * 255, 0, 255)), "L").save(out / "source-face-mask.png")
    return {
        "atlas": "juvenile-atlas.png",
        "size": [1024, 512],
        "front": "heart-disc-only photo projection",
        "rear_sides": "warm cream down",
        "face_mask": "signed-distance heart mask centred at source pixel (256,164)",
        "border_connected_dark_pixels_removed": removed,
        "edge_feather_width_px": 10,
        "face_texture_alpha_coverage": face_alpha_coverage,
        "face_texture_alpha_max": float(alpha.max()),
        "dark_corner_pixels_removed": dark_corner_pixels_removed,
    }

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
    # Preserve the measured contour through the body, but close only the first/last
    # 7% with a smooth cap. This removes the flat top/bottom planes without the
    # whole-body sine taper that made attempt 1 a pointed egg.
    cap_top = np.clip(t / 0.07, 0.0, 1.0); cap_top = cap_top * cap_top * (3.0 - 2.0 * cap_top)
    cap_bottom = np.clip((1.0 - t) / 0.07, 0.0, 1.0); cap_bottom = cap_bottom * cap_bottom * (3.0 - 2.0 * cap_bottom)
    silhouette_cap = np.minimum(cap_top, cap_bottom)
    wy = np.maximum(np.interp(ys, s["y"], s["w"], left=0.002, right=0.002) * silhouette_cap, 0.002).astype(np.float32)
    head_factor = 1.0 + 0.080 * np.exp(-((ys - 0.42) / 0.22) ** 2)
    neck_factor = 1.0 - 0.050 * np.exp(-((ys - 0.08) / 0.12) ** 2)
    shoulder_softness = 1.0 + 0.025 * np.exp(-((ys + 0.02) / 0.20) ** 2)
    wy *= (head_factor * neck_factor * shoulder_softness).astype(np.float32)
    cy = np.interp(ys, s["y"], s["cx"], left=0, right=0).astype(np.float32)
    # Slightly shallower than Run482, with a fuller head and a less spherical lower body.
    depth_factor = 0.55 + 0.085 * np.exp(-((ys - 0.38) / 0.24) ** 2) + 0.015 * np.exp(-((ys + 0.25) / 0.28) ** 2)
    depth = np.maximum(wy * depth_factor, 0.002).astype(np.float32)
    X, Y, Z = xs[:, None, None], ys[None, :, None], zs[None, None, :]
    W, D, C = wy[None, :, None], depth[None, :, None], cy[None, :, None]
    radial = np.sqrt(((X - C) / W) ** 2 + (Z / D) ** 2)
    field = ((radial - 1) * np.minimum(W, D)).astype(np.float32)
    vertical = np.maximum(py0 - Y, Y - py1).astype(np.float32)
    # Polynomial smooth-max rounds the vertical clipping planes into a natural crown and rump.
    smooth_k = 0.045
    h = np.maximum(smooth_k - np.abs(field - vertical), 0.0) / smooth_k
    field = np.maximum(field, vertical) + (h ** 3) * smooth_k / 6.0

    # The source alpha silhouette already contains the juvenile shoulder/wing outline.
    # Do not add detached ellipsoidal wing lobes: they widened Run483 and destabilised connectivity.

    # Align the heart relief to the measured source face centre, not the body origin.
    # The source body centreline is offset at face height; attempt 2 left the disc
    # displaced and clipped one eye. Derive face dimensions from the source mask.
    FACE_CY = 0.86 - (164.0 - float(s["crop"][0])) * float(s["sy"])
    FACE_CX = float(np.interp(FACE_CY, s["y"], s["cx"]))
    FACE_RX, FACE_RY = 124.0 * float(s["sx"]), 108.0 * float(s["sy"])
    xn = (X - FACE_CX) / FACE_RX
    yn = (Y - FACE_CY) / FACE_RY
    hq = xn * xn + yn * yn - 1.0
    heart_f = hq ** 3 - xn * xn * yn ** 3
    heart_gx = 6.0 * xn * hq ** 2 - 2.0 * xn * yn ** 3
    heart_gy = 6.0 * yn * hq ** 2 - 3.0 * xn * xn * yn ** 2
    heart_dist = heart_f / np.maximum(np.sqrt((heart_gx / FACE_RX) ** 2 + (heart_gy / FACE_RY) ** 2), 1e-4)
    heart_fill = np.clip((0.045 - heart_dist) / 0.09, 0.0, 1.0)
    heart_rim = np.exp(-((heart_dist / 0.018) ** 2))
    front_surface = np.exp(-(((Z + D) / 0.055) ** 2))
    eye_y = 0.86 - (150.0 - float(s["crop"][0])) * float(s["sy"])
    eye_dx = 51.0 * float(s["sx"])
    eye_dents = 0.012 * (
        np.exp(-(((X - (FACE_CX + eye_dx)) / 0.044) ** 2) - (((Y - eye_y) / 0.050) ** 2)) +
        np.exp(-(((X - (FACE_CX - eye_dx)) / 0.044) ** 2) - (((Y - eye_y) / 0.050) ** 2))
    )
    bill_y = 0.86 - (214.0 - float(s["crop"][0])) * float(s["sy"])
    bill_bump = 0.020 * np.exp(-(((X - FACE_CX) / 0.042) ** 2) - (((Y - bill_y) / 0.066) ** 2))
    field += (eye_dents - 0.010 * heart_fill - 0.014 * heart_rim - bill_bump) * front_surface

    coarse = RNG.normal(0, 1, (22, 26, 20)).astype(np.float32)
    noise = zoom(coarse, (nx / 22, ny / 26, nz / 20), order=3)[:nx, :ny, :nz]
    noise = gaussian_filter(noise, (1.1, 1.25, 1.0))
    noise /= max(float(noise.std()), 1e-6)
    cap = np.clip((Y - py0) / 0.04, 0, 1) * np.clip((py1 - Y) / 0.04, 0, 1)
    field += (0.00055 * noise * np.clip(1 - np.abs(field) / 0.075, 0, 1) * cap).astype(np.float32)
    dx, dy, dz = xs[1] - xs[0], ys[1] - ys[0], zs[1] - zs[0]
    v, f, _, _ = marching_cubes(field, 0, spacing=(dx, dy, dz), allow_degenerate=False)
    v = (v + np.array([xmin, ymin, zmin], np.float32)).astype(np.float32)
    # Match the source's upright chick silhouette rather than the wide Run483 egg.
    SCALE_X, SCALE_Y, SCALE_Z = 0.90, 1.05, 0.96
    v[:, 0] *= SCALE_X
    v[:, 1] *= SCALE_Y
    v[:, 2] *= SCALE_Z
    f = f.astype(np.int32)
    rgba = np.tile(np.array([250, 247, 237, 255], np.uint8), (len(v), 1))
    body = trimesh.Trimesh(vertices=v, faces=f, vertex_colors=rgba, process=False)
    body.fix_normals()
    if not body.is_watertight:
        trimesh.repair.fill_holes(body)
    parts = sorted(body.split(only_watertight=False), key=lambda m: len(m.faces), reverse=True)
    total_faces = max(sum(len(m.faces) for m in parts), 1)
    discarded_faces = sum(len(m.faces) for m in parts[1:])
    if discarded_faces / total_faces > 0.001:
        raise RuntimeError(f"unexpected detached body islands: components={len(parts)}, discarded_face_fraction={discarded_faces/total_faces:.5f}")
    body = parts[0]
    body.fix_normals()
    v = np.asarray(body.vertices, dtype=np.float32)
    f = np.asarray(body.faces, dtype=np.int32)
    components = len(body.split(only_watertight=False))
    if not body.is_watertight or components != 1:
        raise RuntimeError(f"body topology failed: watertight={body.is_watertight}, components={components}")
    body.export(out / "sculpt-body.ply")

    # Sample the continuous body. Keep the source-photo face and eyes unobscured.
    probs = body.area_faces / max(float(body.area_faces.sum()), 1e-12)
    selected, normals = [], []
    wanted = 3000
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

    # Short, broad, closed four-sided mesoptile tufts. A closed base keeps
    # normals deterministic and avoids the dark open triangular flecks in attempt 1.
    hv, hf, hc = [], [], []
    sides = 4
    for p, n in zip(selected, normals):
        n = n / max(np.linalg.norm(n), 1e-8)
        down = np.array([0.0, -1.0, 0.0])
        tangent = down - np.dot(down, n) * n
        raw = RNG.normal(size=3)
        tangent += 0.08 * (raw - np.dot(raw, n) * n)
        direction = tangent * 0.97 + n * 0.12
        direction /= max(np.linalg.norm(direction), 1e-8)
        length = float(RNG.uniform(0.012, 0.018))
        width = float(RNG.uniform(0.0035, 0.0048))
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
            shade = (0.982 + warm * 0.35, 0.960 + warm * 0.25, 0.910 + warm * 0.18)
            hc.append([int(np.clip(c * 255, 0, 255)) for c in shade] + [255])
        hv.append(tip.tolist())
        tip_shade = (0.994 + warm * 0.20, 0.978 + warm * 0.16, 0.938 + warm * 0.12)
        hc.append([int(np.clip(c * 255, 0, 255)) for c in tip_shade] + [255])
        for k in range(sides):
            hf.append([start + k, start + (k + 1) % sides, start + sides])
        # Close the tuft base with two triangles; its normal faces into the coat.
        hf.append([start, start + 2, start + 1])
        hf.append([start, start + 3, start + 2])
    hair = trimesh.Trimesh(vertices=np.asarray(hv, np.float32), faces=np.asarray(hf, np.int32), vertex_colors=np.asarray(hc, np.uint8), process=False)
    hair.fix_normals()
    hair.export(out / "soft-down-groom.ply")

    projection = {
        "sx": s["sx"] * SCALE_X,
        "sy": s["sy"] * SCALE_Y,
        "top": s["crop"][0],
        "y0": 0.86 * SCALE_Y,
        "center_y": (s["y"] * SCALE_Y).tolist(),
        "center_x": (s["cx"] * SCALE_X).tolist(),
        "face_cx": FACE_CX * SCALE_X,
        "face_rx": FACE_RX * SCALE_X,
        "face_ry": FACE_RY * SCALE_Y,
        "face_cy": FACE_CY * SCALE_Y,
        "body_scale": [SCALE_X, SCALE_Y, SCALE_Z],
        "atlas": atlas
    }
    (out / "projection.json").write_text(json.dumps(projection, indent=2))
    stats = {
        "run":484,"attempt":a.attempt,"method":"upright alpha-silhouette SDF juvenile body + heart-disc-only photo projection + dense short ivory mesoptile down",
        "provider":"local CPU / Blender / NumPy / SciPy / scikit-image / Pillow; no paid endpoint",
        "seed":seed,"source_sha256":s["sha"],"source_size":s["size"],"source_crop_rows":s["crop"],
        "source_foreground_fraction":s["fraction"],"body_scale":[SCALE_X,SCALE_Y,SCALE_Z],
        "depth_profile":"slimmer depth, fuller head, subtle integrated shoulder fullness; no detached wing lobes",
        "front_relief":"scaled heart disc, recessed eyes and raised bill sculpted into continuous SDF surface",
        "photo_texture_atlas":atlas,"down_strands":len(selected),"down_sides":sides,"down_geometry":"3,000 broad closed four-sided soft ivory mesoptile tufts",
        "discarded_small_component_faces":int(discarded_faces),
        "body_vertices":len(body.vertices),"body_triangles":len(body.faces),"body_watertight":bool(body.is_watertight),
        "body_components":components,"body_winding_consistent":bool(body.is_winding_consistent),
        "down_vertices":len(hair.vertices),"down_triangles":len(hair.faces),"release":"ART_UNAPPROVED_NO_RELEASE"
    }
    (out / "sculpt-stats.json").write_text(json.dumps(stats, indent=2))
    print(json.dumps(stats, indent=2))

if __name__ == "__main__":
    main()
