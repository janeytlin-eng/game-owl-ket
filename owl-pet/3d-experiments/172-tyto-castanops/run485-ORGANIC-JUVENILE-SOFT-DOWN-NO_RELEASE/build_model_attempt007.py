#!/usr/bin/env python3
"""Run485 attempt 7: sculpted juvenile proportions, feather-blended heart disc and soft ivory down."""
import argparse, hashlib, json, math
from pathlib import Path
import numpy as np, trimesh
from PIL import Image, ImageDraw
from scipy.ndimage import binary_propagation, distance_transform_edt, gaussian_filter, gaussian_filter1d, zoom
from skimage.measure import marching_cubes

SEED = 485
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
    source_alpha = arr[:, :, 3]
    yy, xx = np.mgrid[0:arr.shape[0], 0:arr.shape[1]].astype(np.float32)

    # Build a clean, softly feathered heart boundary. The source photo supplies
    # the facial interior (eyes, bill and facial plumage); a restrained warm rim
    # is rebuilt procedurally so the old cutout edge cannot read as a sticker.
    xn = (xx - 256.0) / 112.0
    yn = (164.0 - yy) / 100.0
    hq = xn * xn + yn * yn - 1.0
    heart_f = hq ** 3 - xn * xn * yn ** 3
    heart_gx = 6.0 * xn * hq ** 2 - 2.0 * xn * yn ** 3
    heart_gy = 6.0 * yn * hq ** 2 - 3.0 * xn * xn * yn ** 2
    heart_dist = heart_f / np.maximum(np.sqrt(heart_gx ** 2 + heart_gy ** 2), 1e-4)

    inside = 1.0 - np.clip((heart_dist + 0.020) / 0.055, 0.0, 1.0)
    inside = inside * inside * (3.0 - 2.0 * inside)
    alpha = source_alpha * inside
    core = inside > 0.72
    core_dark = int(np.count_nonzero(lum[core] < 0.50))
    core_std = float(np.std(rgb[core]))
    source_alpha_coverage = float(np.mean(source_alpha[core]))
    if int(core.sum()) < 5000 or core_dark < 80 or core_std < 0.075:
        raise RuntimeError(f"source face failed atlas QC: core={int(core.sum())}, dark={core_dark}, rgb_std={core_std:.4f}")
    if float(alpha.max()) < 0.95:
        raise RuntimeError(f"face atlas alpha unexpectedly empty: max={float(alpha.max()):.4f}")

    # Preserve the facial details, but lift the pale down toward the same warm
    # ivory as the body so the projected patch has no abrupt colour jump.
    lum = rgb[:, :, 0] * 0.2126 + rgb[:, :, 1] * 0.7152 + rgb[:, :, 2] * 0.0722
    dark_corner = (xx > 360) & (yy < 160)
    alpha[dark_corner] = 0.0
    lift = np.clip((lum - 0.16) / 0.62, 0.0, 1.0) * 0.50
    graded = np.clip(rgb * (1.0 - lift[:, :, None]) + CREAM[None, None, :] * lift[:, :, None], 0, 1)
    composite = graded * alpha[:, :, None] + CREAM[None, None, :] * (1.0 - alpha[:, :, None])

    # A soft, low-contrast heart rim replaces the irregular photographic cutout
    # edge. Its outer halo is ivory, with a warmer inner feather line.
    centerline = np.exp(-(((heart_dist - 0.004) / 0.020) ** 2))
    outer_halo = np.exp(-(((heart_dist - 0.034) / 0.030) ** 2))
    warm_rim = np.array([0.72, 0.57, 0.41], dtype=np.float32)
    pale_rim = np.array([0.985, 0.956, 0.900], dtype=np.float32)
    rim_alpha = np.clip(centerline * 0.24 + outer_halo * 0.14, 0.0, 0.34)
    rim_colour = pale_rim[None, None, :] * (1.0 - centerline[:, :, None] * 0.45) + warm_rim[None, None, :] * (centerline[:, :, None] * 0.45)
    composite = composite * (1.0 - rim_alpha[:, :, None]) + rim_colour * rim_alpha[:, :, None]

    # Short tangent strokes imitate overlapping facial down around the heart
    # perimeter and visually merge the disc into the surrounding coat.
    face_image = Image.fromarray(np.uint8(np.clip(composite * 255, 0, 255)), "RGB")
    draw = ImageDraw.Draw(face_image)
    ry, rx = np.where((heart_dist > -0.060) & (heart_dist < 0.065))
    if len(rx):
        for _ in range(520):
            idx = int(RNG.integers(0, len(rx)))
            px, py = int(rx[idx]), int(ry[idx])
            tx, ty = -float(heart_gy[py, px]), float(heart_gx[py, px])
            norm = max(math.hypot(tx, ty), 1e-6)
            tx, ty = tx / norm, ty / norm
            length = float(RNG.uniform(3.0, 7.0))
            tone = int(RNG.integers(-5, 6))
            colour = (int(np.clip(242 + tone, 0, 255)),
                      int(np.clip(225 + tone, 0, 255)),
                      int(np.clip(192 + tone, 0, 255)))
            draw.line((px - tx * length * 0.5, py - ty * length * 0.5,
                       px + tx * length * 0.5, py + ty * length * 0.5), fill=colour, width=1)
    left = face_image
    left_pixels = np.asarray(left, dtype=np.uint8)
    atlas_dark_pixels = int(np.count_nonzero(np.mean(left_pixels.astype(np.float32), axis=2) < 145))
    atlas_rgb_std = float(np.std(left_pixels.astype(np.float32)))
    if atlas_dark_pixels < 150 or atlas_rgb_std < 15.0:
        raise RuntimeError(f"generated heart atlas is visually blank: dark={atlas_dark_pixels}, rgb_std={atlas_rgb_std:.2f}")

    # Side/rear tile: low-frequency cream variation plus fine, short fibre marks.
    base_rgb = np.uint8(np.clip(CREAM * 255, 0, 255))
    right_arr = np.empty((512, 512, 3), np.uint8)
    coarse = RNG.normal(0, 1, (64, 64)).astype(np.float32)
    low = zoom(coarse, (8, 8), order=3)[:512, :512]
    low = gaussian_filter(low, 1.1)
    low /= max(float(low.std()), 1e-6)
    fine = RNG.normal(0, 1, (512, 512)).astype(np.float32)
    for channel, amplitude in enumerate((1.3, 1.6, 1.9)):
        right_arr[:, :, channel] = np.uint8(np.clip(base_rgb[channel] + low * amplitude + fine * 0.45, 0, 255))
    fiber_tile = Image.fromarray(right_arr, "RGB")
    fiber_draw = ImageDraw.Draw(fiber_tile)
    for _ in range(3200):
        fx = int(RNG.integers(0, 512)); fy = int(RNG.integers(0, 512))
        fl = int(RNG.integers(3, 11)); fd = int(RNG.integers(-2, 3))
        tone = int(RNG.integers(-6, 7))
        stroke = tuple(int(np.clip(int(base_rgb[k]) + tone + (0 if k == 0 else -2 if k == 1 else -5), 0, 255)) for k in range(3))
        fiber_draw.line((fx, fy, fx + fd, fy + fl), fill=stroke, width=1)
    right_arr = np.asarray(fiber_tile, dtype=np.uint8).copy()
    atlas = Image.new("RGB", (1024, 512), tuple(int(x * 255) for x in CREAM))
    atlas.paste(left, (0, 0))
    atlas.paste(Image.fromarray(right_arr, "RGB"), (512, 0))
    atlas.save(out / "juvenile-atlas.png", optimize=True)
    Image.fromarray(np.uint8(np.clip(inside * 255, 0, 255)), "L").save(out / "source-face-mask.png")
    face_alpha_coverage = float(np.count_nonzero(alpha > 0.50) / alpha.size)
    if face_alpha_coverage < 0.015 or float(alpha.max()) < 0.95:
        raise RuntimeError(f"face atlas alpha unexpectedly empty: coverage={face_alpha_coverage:.5f}, max={float(alpha.max()):.4f}")
    return {
        "atlas": "juvenile-atlas.png",
        "size": [1024, 512],
        "front": "source facial interior + procedural soft heart rim",
        "rear_sides": "warm cream down with fine fibre marks",
        "face_mask": "soft signed-distance heart mask centred at source pixel (256,164)",
        "border_connected_dark_pixels_removed": removed,
        "face_texture_alpha_coverage": face_alpha_coverage,
        "face_texture_alpha_max": float(alpha.max()),
        "procedural_heart_rim": True,
        "face_core_pixels": int(core.sum()),
        "face_core_dark_pixels": core_dark,
        "face_core_rgb_std": core_std,
        "source_alpha_coverage_in_core": source_alpha_coverage,
        "atlas_dark_pixels": atlas_dark_pixels,
        "atlas_rgb_std": atlas_rgb_std,
        "tangent_down_strokes": 520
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

    nx, ny, nz = 132, 150, 110
    xmin, xmax, ymin, ymax, zmin, zmax = -0.82, 0.82, -0.84, 0.96, -0.68, 0.68
    xs = np.linspace(xmin, xmax, nx, dtype=np.float32)
    ys = np.linspace(ymin, ymax, ny, dtype=np.float32)
    zs = np.linspace(zmin, zmax, nz, dtype=np.float32)
    py0, py1 = float(s["y"][0]), float(s["y"][-1])
    t = np.clip((ys - py0) / (py1 - py0), 0, 1)
    # Preserve the measured contour through the body, but close only the first/last
    # 7% with a smooth cap. This removes the flat top/bottom planes without the
    # whole-body sine taper that made attempt 1 a pointed egg.
    cap_top = np.clip(t / 0.13, 0.0, 1.0); cap_top = cap_top * cap_top * (3.0 - 2.0 * cap_top)
    cap_bottom = np.clip((1.0 - t) / 0.16, 0.0, 1.0); cap_bottom = cap_bottom * cap_bottom * (3.0 - 2.0 * cap_bottom)
    silhouette_cap = np.minimum(cap_top, cap_bottom)
    source_w = np.maximum(np.interp(ys, s["y"], s["w"], left=0.002, right=0.002) * silhouette_cap, 0.002).astype(np.float32)
    # Blend the measured alpha contour with a rounded juvenile ellipsoid profile.
    # The analytic component prevents a nearly cylindrical, box-like torso while
    # retaining the reference's shoulder and rump proportions.
    u = np.clip((ys - py0) / (py1 - py0), 0.0, 1.0)
    # A broad, rounded crown and two subtly blended head/torso volume lobes
    # avoid the nearly spherical ball produced by a single symmetric profile.
    u_round = np.clip(0.035 + 0.93 * u, 0.0, 1.0)
    ellipse = np.clip(np.sin(np.pi * u_round), 0.0, 1.0)
    head_lobe = np.exp(-((ys - 0.38) / 0.25) ** 2)
    belly_lobe = np.exp(-((ys + 0.23) / 0.32) ** 2)
    neck_taper = np.exp(-((ys - 0.045) / 0.12) ** 2)
    shoulder_lobe = np.exp(-((ys - 0.015) / 0.22) ** 2)
    analytic_w = 0.69 * np.power(ellipse, 0.56)
    analytic_w *= (1.0 + 0.10 * head_lobe + 0.045 * belly_lobe - 0.065 * neck_taper)
    wy = (0.34 * source_w + 0.66 * analytic_w).astype(np.float32)
    wy *= (1.0 + 0.025 * shoulder_lobe).astype(np.float32)
    cy = (0.55 * np.interp(ys, s["y"], s["cx"], left=0, right=0)).astype(np.float32)
    # A slightly fuller side profile gives a true rounded chick rather than a slab.
    depth_factor = 0.73 + 0.065 * head_lobe + 0.035 * belly_lobe - 0.025 * neck_taper
    depth = np.maximum(wy * depth_factor, 0.002).astype(np.float32)
    X, Y, Z = xs[:, None, None], ys[None, :, None], zs[None, None, :]
    W, D, C = wy[None, :, None], depth[None, :, None], cy[None, :, None]
    radial = np.sqrt(((X - C) / W) ** 2 + (Z / D) ** 2)
    field = ((radial - 1) * np.minimum(W, D)).astype(np.float32)
    vertical = np.maximum(py0 - Y, Y - py1).astype(np.float32)
    # Polynomial smooth-max rounds the vertical clipping planes into a natural crown and rump.
    smooth_k = 0.075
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
    field += (eye_dents + 0.0045 * heart_fill - 0.0100 * heart_rim - bill_bump) * front_surface
    # Subtle side-surface wing lobes and a shallow feather-tract groove are
    # sculpted into the same continuous body, not separate geometry islands.
    side_surface = np.exp(-(((np.abs(Z) - D) / 0.060) ** 2))
    wing_lobe = np.exp(-(((np.abs(X) - 0.535) / 0.155) ** 2) - (((Y + 0.12) / 0.30) ** 2))
    wing_tract = np.exp(-(((np.abs(X) - 0.625) / 0.032) ** 2) - (((Y + 0.10) / 0.34) ** 2))
    field += (-0.0060 * wing_lobe + 0.0014 * wing_tract) * side_surface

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
    SCALE_X, SCALE_Y, SCALE_Z = 0.94, 1.05, 0.97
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
    if len(body.vertices) >= 65535:
        raise RuntimeError(f"body mesh has {len(body.vertices)} vertices; reduce grid before Blender PLY import")
    body.export(out / "sculpt-body.ply")

    # Sample the continuous body. Keep the source-photo face and eyes unobscured.
    probs = body.area_faces / max(float(body.area_faces.sum()), 1e-12)
    selected, normals = [], []
    wanted = 4200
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
        hx = (col - 256.0) / 112.0
        hy = (164.0 - row) / 100.0
        hq = hx * hx + hy * hy - 1.0
        heart_f = hq ** 3 - hx * hx * hy ** 3
        heart_gx = 6.0 * hx * hq ** 2 - 2.0 * hx * hy ** 3
        heart_gy = 6.0 * hy * hq ** 2 - 3.0 * hx * hx * hy ** 2
        heart_dist = heart_f / np.maximum(np.sqrt(heart_gx ** 2 + heart_gy ** 2), 1e-4)
        # Fibres stop only inside the actual heart interior; the outer rim is
        # allowed to overlap the face edge and soften the photographic seam.
        face_zone = (pts[:, 2] < -0.10) & (heart_dist < -0.028)
        keep = ~face_zone
        for p, n in zip(pts[keep], ns[keep]):
            selected.append(p)
            normals.append(n)
            if len(selected) >= wanted:
                break
    if len(selected) < wanted:
        raise RuntimeError(f"only sampled {len(selected)} down fibres")

    # Two-stage tapered three-sided fibres: longer and narrower than the
    # dotted stubble in attempt 5, with a soft bend and a closed base.
    hv, hf, hc = [], [], []
    sides = 3
    for p, n in zip(selected, normals):
        n = n / max(np.linalg.norm(n), 1e-8)
        down = np.array([0.0, -1.0, 0.0])
        tangent = down - np.dot(down, n) * n
        raw = RNG.normal(size=3)
        tangent += 0.20 * (raw - np.dot(raw, n) * n)
        if np.linalg.norm(tangent) < 1e-6:
            tangent = np.cross(n, np.array([1.0, 0.0, 0.0]))
        direction = tangent * 0.78 + n * 0.30
        direction /= max(np.linalg.norm(direction), 1e-8)
        length = float(RNG.uniform(0.046, 0.066))
        width = float(RNG.uniform(0.0045, 0.0060))
        base = p + n * 0.0007
        aa = np.cross(direction, n)
        if np.linalg.norm(aa) < 1e-6:
            aa = np.cross(direction, np.array([1.0, 0.0, 0.0]))
        aa /= max(np.linalg.norm(aa), 1e-8)
        bb = np.cross(direction, aa)
        bend = aa * float(RNG.uniform(-0.0040, 0.0040))
        mid = p + direction * (length * 0.58) + bend + n * 0.0010
        tip = p + direction * length + bend * 1.45 + n * 0.0010
        start = len(hv)
        warm = float(RNG.uniform(-0.006, 0.006))
        for k in range(sides):
            ang = 2 * math.pi * k / sides
            radial = math.cos(ang) * aa + math.sin(ang) * bb
            base_pos = base + width * radial
            mid_pos = mid + width * 0.62 * radial
            hv.extend([base_pos.tolist(), mid_pos.tolist()])
            base_col = (0.973 + warm, 0.953 + warm * 0.8, 0.908 + warm * 0.6)
            mid_col = (0.989 + warm * 0.5, 0.972 + warm * 0.4, 0.936 + warm * 0.3)
            hc.append([int(np.clip(c * 255, 0, 255)) for c in base_col] + [255])
            hc.append([int(np.clip(c * 255, 0, 255)) for c in mid_col] + [255])
        hv.append(tip.tolist())
        tip_col = (0.998 + warm * 0.2, 0.991 + warm * 0.15, 0.972 + warm * 0.1)
        hc.append([int(np.clip(c * 255, 0, 255)) for c in tip_col] + [255])
        for k in range(sides):
            nxt = (k + 1) % sides
            bk, bn = start + 2*k, start + 2*nxt
            mk, mn = bk + 1, bn + 1
            hf.append([bk, bn, mn]); hf.append([bk, mn, mk])
            hf.append([mk, mn, start + 2*sides])
        hf.append([start, start + 4, start + 2])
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
        "run":485,"attempt":a.attempt,"method":"rounded head/torso SDF juvenile body + feather-blended heart facial disc + longer ivory mesoptile down",
        "provider":"local CPU / Blender / NumPy / SciPy / scikit-image / Pillow; no paid endpoint",
        "seed":seed,"source_sha256":s["sha"],"source_size":s["size"],"source_crop_rows":s["crop"],
        "source_foreground_fraction":s["fraction"],"body_scale":[SCALE_X,SCALE_Y,SCALE_Z],
        "depth_profile":"slimmer depth, fuller head, subtle integrated shoulder fullness; no detached wing lobes",
        "front_relief":"scaled heart disc, recessed eyes and raised bill sculpted into continuous SDF surface",
        "photo_texture_atlas":atlas,"down_strands":len(selected),"down_sides":sides,"down_geometry":"4,200 longer two-stage tapered curved three-sided ivory mesoptile fibres",
        "discarded_small_component_faces":int(discarded_faces),
        "body_vertices":len(body.vertices),"body_triangles":len(body.faces),"body_watertight":bool(body.is_watertight),
        "body_components":components,"body_winding_consistent":bool(body.is_winding_consistent),
        "down_vertices":len(hair.vertices),"down_triangles":len(hair.faces),"release":"ART_UNAPPROVED_NO_RELEASE"
    }
    (out / "sculpt-stats.json").write_text(json.dumps(stats, indent=2))
    print(json.dumps(stats, indent=2))

if __name__ == "__main__":
    main()
