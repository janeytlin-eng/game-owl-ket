#!/usr/bin/env python3
"""Run484 attempt 10: stricter black-canvas removal, softened silhouette alignment and fine side/rear down fibres."""
import argparse, hashlib, json, math
from pathlib import Path
import numpy as np, trimesh
from PIL import Image, ImageDraw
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

    # The reference contains disconnected, fully opaque near-black rectangles
    # inside its transparent canvas. Edge flood-fill alone cannot remove them.
    # Preserve only the genuine dark facial details and the small feet region;
    # everything else that is nearly black is background contamination.
    yy, xx = np.mgrid[0:arr.shape[0], 0:arr.shape[1]]
    # Protect only the actual face interior and the small foot/claw area.
    # The previous implicit heart mask was too generous at the upper lobes;
    # it preserved opaque black canvas pixels outside the visible disc.
    face_protect = (((xx - 256.0) / 112.0) ** 2 + ((yy - 164.0) / 105.0) ** 2) < 1.0
    feet_protect = (yy > 400) & (yy < 490) & (xx > 110) & (xx < 360)
    # Remove dark canvas contamination even when it is disconnected from the
    # image border. Eyes/bill remain protected by the compact face region.
    isolated_black = (lum < 0.22) & (arr[:, :, 3] > 16) & ~face_protect & ~feet_protect
    arr[:, :, 3][isolated_black] = 0
    return arr, int(border_background.sum() + isolated_black.sum())

def silhouette(path):
    arr, _ = clean_rgba(path)
    mask = arr[:, :, 3] > 16
    rows = np.where(mask.any(axis=1))[0]
    if len(rows) == 0:
        raise RuntimeError("empty source alpha")
    top = max(int(rows.min()), 20)
    bottom = min(int(rows.max()), 398)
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
    source_alpha = arr[:, :, 3].copy()
    yy, xx = np.mgrid[0:arr.shape[0], 0:arr.shape[1]].astype(np.float32)

    # Attempt 9 maps the complete cut-out chick onto the front hemisphere.
    # This restores the source's real down texture and lets the heart-shaped
    # facial disc emerge from the same image instead of reading as a pasted patch.
    dark_corner = (xx > 360) & (yy < 160)
    dark_corner_pixels_removed = int(np.count_nonzero((source_alpha > 0.05) & dark_corner))
    source_alpha[dark_corner] = 0.0
    source_alpha = gaussian_filter(source_alpha, 0.42)
    source_alpha = np.clip(source_alpha, 0.0, 1.0)

    lum = rgb[:, :, 0] * 0.2126 + rgb[:, :, 1] * 0.7152 + rgb[:, :, 2] * 0.0722
    # Very restrained warm lift on the lower body only; preserve the eye,
    # beak and brown heart rim so the face remains readable.
    body_region = np.clip((yy - 230.0) / 70.0, 0.0, 1.0)
    lift = np.clip((lum - 0.10) / 0.78, 0.0, 1.0) * 0.13 * body_region
    graded = rgb * (1.0 - lift[:, :, None]) + CREAM[None, None, :] * lift[:, :, None]
    gray = np.mean(graded, axis=2, keepdims=True)
    graded = np.clip(graded * 0.965 + gray * 0.035, 0.0, 1.0)
    composite = graded * source_alpha[:, :, None] + CREAM[None, None, :] * (1.0 - source_alpha[:, :, None])
    front_tile = Image.fromarray(np.uint8(np.clip(composite * 255, 0, 255)), "RGB")

    # Side/rear atlas: low-contrast cream fibres, deliberately subtler than
    # the front photo so the quarter view blends without a hard colour seam.
    base_rgb = np.uint8(np.clip(CREAM * 255, 0, 255))
    right_arr = np.empty((512, 512, 3), np.uint8)
    coarse = RNG.normal(0, 1, (64, 64)).astype(np.float32)
    low = zoom(coarse, (8, 8), order=3)[:512, :512]
    low = gaussian_filter(low, 1.2)
    low /= max(float(low.std()), 1e-6)
    fine = RNG.normal(0, 1, (512, 512)).astype(np.float32)
    for channel, amplitude in enumerate((1.0, 1.2, 1.5)):
        right_arr[:, :, channel] = np.uint8(np.clip(base_rgb[channel] + low * amplitude + fine * 0.32, 0, 255))
    fiber_tile = Image.fromarray(right_arr, "RGB")
    fiber_draw = ImageDraw.Draw(fiber_tile)
    for _ in range(1500):
        fx = int(RNG.integers(0, 512)); fy = int(RNG.integers(0, 512))
        fl = int(RNG.integers(3, 9)); fd = int(RNG.integers(-2, 3))
        tone = int(RNG.integers(-4, 5))
        stroke = tuple(int(np.clip(int(base_rgb[k]) + tone + (0 if k == 0 else -1 if k == 1 else -3), 0, 255)) for k in range(3))
        fiber_draw.line((fx, fy, fx + fd, fy + fl), fill=stroke, width=1)
    atlas = Image.new("RGB", (1024, 512), tuple(int(x * 255) for x in CREAM))
    atlas.paste(front_tile, (0, 0))
    atlas.paste(fiber_tile, (512, 0))
    atlas.save(out / "juvenile-atlas.png", optimize=True)

    xn = (xx - 256.0) / 112.0
    yn = (164.0 - yy) / 100.0
    hq = xn * xn + yn * yn - 1.0
    heart_f = hq ** 3 - xn * xn * yn ** 3
    heart_gx = 6.0 * xn * hq ** 2 - 2.0 * xn * yn ** 3
    heart_gy = 6.0 * yn * hq ** 2 - 3.0 * xn * xn * yn ** 2
    heart_dist = heart_f / np.maximum(np.sqrt(heart_gx ** 2 + heart_gy ** 2), 1e-4)
    face_mask = np.clip((0.020 - heart_dist) / 0.060, 0.0, 1.0)
    face_mask = face_mask * face_mask * (3.0 - 2.0 * face_mask)
    Image.fromarray(np.uint8(np.clip(face_mask * 255, 0, 255)), "L").save(out / "source-face-mask.png")
    return {
        "atlas": "juvenile-atlas.png",
        "size": [1024, 512],
        "front": "complete juvenile cut-out photo projected onto the front hemisphere",
        "rear_sides": "warm cream down with low-contrast fibre atlas",
        "face_mask": "heart-shaped relief reference centred at source pixel (256,164)",
        "background_dark_pixels_removed": removed,
        "photo_alpha_coverage": float(np.count_nonzero(source_alpha > 0.5) / source_alpha.size),
        "photo_alpha_max": float(source_alpha.max()),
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
    cap_top = np.clip(t / 0.085, 0.0, 1.0); cap_top = cap_top * cap_top * (3.0 - 2.0 * cap_top)
    cap_bottom = np.clip((1.0 - t) / 0.12, 0.0, 1.0); cap_bottom = cap_bottom * cap_bottom * (3.0 - 2.0 * cap_bottom)
    silhouette_cap = np.minimum(cap_top, cap_bottom)
    source_w = np.maximum(np.interp(ys, s["y"], s["w"], left=0.002, right=0.002) * silhouette_cap, 0.002).astype(np.float32)
    # Blend the measured alpha contour with a rounded juvenile ellipsoid profile.
    # The analytic component prevents a nearly cylindrical, box-like torso while
    # retaining the reference's shoulder and rump proportions.
    u = np.clip((ys - py0) / (py1 - py0), 0.0, 1.0)
    ellipse = np.clip(np.sin(np.pi * u), 0.0, 1.0)
    analytic_w = 0.70 * np.power(ellipse, 0.72)
    analytic_w *= 1.0 + 0.105 * np.exp(-((ys - 0.46) / 0.25) ** 2)
    wy = (0.82 * source_w + 0.18 * analytic_w).astype(np.float32)
    head_factor = 1.0 + 0.065 * np.exp(-((ys - 0.43) / 0.25) ** 2)
    neck_factor = 1.0 - 0.035 * np.exp(-((ys - 0.06) / 0.14) ** 2)
    shoulder_softness = 1.0 + 0.018 * np.exp(-((ys + 0.02) / 0.22) ** 2)
    wy *= (head_factor * neck_factor * shoulder_softness).astype(np.float32)
    cy = (0.85 * np.interp(ys, s["y"], s["cx"], left=0, right=0)).astype(np.float32)
    # Fuller front-to-back volume gives the chick a soft, rounded cross-section.
    depth_factor = 0.68 + 0.055 * np.exp(-((ys - 0.40) / 0.26) ** 2) + 0.020 * np.exp(-((ys + 0.24) / 0.30) ** 2)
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
    FACE_RX, FACE_RY = 112.0 * float(s["sx"]), 100.0 * float(s["sy"])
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
    eye_dents = 0.0075 * (
        np.exp(-(((X - (FACE_CX + eye_dx)) / 0.044) ** 2) - (((Y - eye_y) / 0.050) ** 2)) +
        np.exp(-(((X - (FACE_CX - eye_dx)) / 0.044) ** 2) - (((Y - eye_y) / 0.050) ** 2))
    )
    bill_y = 0.86 - (214.0 - float(s["crop"][0])) * float(s["sy"])
    bill_bump = 0.014 * np.exp(-(((X - FACE_CX) / 0.042) ** 2) - (((Y - bill_y) / 0.066) ** 2))
    field += (eye_dents - 0.0038 * heart_fill - 0.0030 * heart_rim - bill_bump) * front_surface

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
    SCALE_X, SCALE_Y, SCALE_Z = 0.90, 1.00, 0.95
    v[:, 0] *= SCALE_X
    v[:, 1] *= SCALE_Y
    v[:, 2] *= SCALE_Z
    f = f.astype(np.int32)
    rgba = np.tile(np.array([250, 247, 237, 255], np.uint8), (len(v), 1))
    body = trimesh.Trimesh(vertices=v, faces=f, vertex_colors=rgba, process=False)
    body.fix_normals()
    if not body.is_watertight:
        trimesh.repair.fill_holes(body)
        body.remove_unreferenced_vertices()
        body.process(validate=True)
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
        raise RuntimeError(f"body topology failed: watertight={body.is_watertight}, components={components}, boundary_edges={len(body.edges_boundary)}, euler={body.euler_number}")
    body.export(out / "sculpt-body.ply")

    # Sample the continuous body. Keep the source-photo face and eyes unobscured.
    probs = body.area_faces / max(float(body.area_faces.sum()), 1e-12)
    selected, normals = [], []
    wanted = 1500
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
        # The front hemisphere already carries the source's real fluffy down.
        # Add geometry only to the side and rear, never over the heart disc or photo.
        keep = (pts[:, 2] > -0.08) & (row > 82) & (row < 390) & (col > 38) & (col < 474)
        for p, n in zip(pts[keep], ns[keep]):
            selected.append(p)
            normals.append(n)
            if len(selected) >= wanted:
                break
    if len(selected) < wanted:
        raise RuntimeError(f"only sampled {len(selected)} down fibres")

    # Fine, rounded, curved down fibres. Four-sided tapered tubes avoid the
    # bright triangular shards from the previous three-sided broad tufts.
    hv, hf, hc = [], [], []
    sides = 4
    ring_t = (0.0, 0.48, 0.82)
    ring_r = (1.0, 0.66, 0.30)
    for p, n in zip(selected, normals):
        n = n / max(np.linalg.norm(n), 1e-8)
        down = np.array([0.0, -1.0, 0.0])
        tangent = down - np.dot(down, n) * n
        raw = RNG.normal(size=3)
        tangent += 0.06 * (raw - np.dot(raw, n) * n)
        if np.linalg.norm(tangent) < 1e-6:
            tangent = np.cross(n, np.array([1.0, 0.0, 0.0]))
        direction = tangent * 0.94 + n * 0.10
        direction /= max(np.linalg.norm(direction), 1e-8)
        length = float(RNG.uniform(0.022, 0.032))
        width = float(RNG.uniform(0.0028, 0.0038))
        base = p + n * 0.00035
        aa = np.cross(direction, n)
        if np.linalg.norm(aa) < 1e-6:
            aa = np.cross(direction, np.array([1.0, 0.0, 0.0]))
        aa /= max(np.linalg.norm(aa), 1e-8)
        bb = np.cross(direction, aa)
        bend = aa * float(RNG.uniform(-0.0018, 0.0018))
        first = len(hv)
        warm = float(RNG.uniform(-0.0035, 0.0035))
        for t, radius_factor in zip(ring_t, ring_r):
            centerline = base + direction * (length * t) + bend * math.sin(math.pi * t) + n * 0.00035
            if t < 0.1:
                color = (0.936 + warm, 0.911 + warm * 0.7, 0.846 + warm * 0.5)
            elif t < 0.7:
                color = (0.956 + warm, 0.936 + warm * 0.7, 0.878 + warm * 0.5)
            else:
                color = (0.973 + warm, 0.954 + warm * 0.5, 0.908 + warm * 0.4)
            rgba_col = [int(np.clip(c * 255, 0, 255)) for c in color] + [255]
            for k in range(sides):
                ang = 2 * math.pi * k / sides
                radial = math.cos(ang) * aa + math.sin(ang) * bb
                hv.append((centerline + width * radius_factor * radial).tolist())
                hc.append(rgba_col)
        tip = base + direction * length + bend * 0.55 + n * 0.00035
        tip_index = len(hv)
        hv.append(tip.tolist())
        hc.append([249, 245, 233, 255])
        for ring in range(2):
            a0 = first + ring * sides
            b0 = a0 + sides
            for k in range(sides):
                nxt = (k + 1) % sides
                v0, v1, v2, v3 = a0 + k, a0 + nxt, b0 + k, b0 + nxt
                hf.append([v0, v1, v3])
                hf.append([v0, v3, v2])
        last = first + 2 * sides
        for k in range(sides):
            hf.append([last + k, last + (k + 1) % sides, tip_index])
        hf.append([first, first + 2, first + 1])
        hf.append([first, first + 3, first + 2])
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
        "run":484,"attempt":a.attempt,"method":"rounded cleaned-contour juvenile SDF body + smooth full-front projection + fine side/rear cream fibres",
        "provider":"local CPU / Blender / NumPy / SciPy / scikit-image / Pillow; no paid endpoint",
        "seed":seed,"source_sha256":s["sha"],"source_size":s["size"],"source_crop_rows":s["crop"],
        "source_foreground_fraction":s["fraction"],"body_scale":[SCALE_X,SCALE_Y,SCALE_Z],
        "depth_profile":"slimmer depth, fuller head, subtle integrated shoulder fullness; no detached wing lobes",
        "front_relief":"scaled heart disc, recessed eyes and raised bill sculpted into continuous SDF surface",
        "photo_texture_atlas":atlas,"down_strands":len(selected),"down_sides":sides,"down_geometry":"1,500 fine four-sided curved cream down fibres on the side/rear only",
        "discarded_small_component_faces":int(discarded_faces),
        "body_vertices":len(body.vertices),"body_triangles":len(body.faces),"body_watertight":bool(body.is_watertight),
        "body_components":components,"body_winding_consistent":bool(body.is_winding_consistent),
        "down_vertices":len(hair.vertices),"down_triangles":len(hair.faces),"release":"ART_UNAPPROVED_NO_RELEASE"
    }
    (out / "sculpt-stats.json").write_text(json.dumps(stats, indent=2))
    print(json.dumps(stats, indent=2))

if __name__ == "__main__":
    main()
