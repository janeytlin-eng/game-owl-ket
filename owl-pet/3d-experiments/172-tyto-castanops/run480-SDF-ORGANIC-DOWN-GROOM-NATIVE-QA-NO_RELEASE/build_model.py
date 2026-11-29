#!/usr/bin/env python3
"""Original implicit-surface juvenile Tyto sculpt with baked soft-down relief.
CPU-only, deterministic, no external model/API. Outputs vertex-coloured PLY meshes.
"""
from __future__ import annotations
import argparse, hashlib, json, math, os
from pathlib import Path

import numpy as np
import trimesh
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom
from skimage.measure import marching_cubes

SEED = 481
RNG = np.random.default_rng(SEED)

def smooth_min(a, b, k):
    h = np.maximum(k - np.abs(a - b), 0.0) / k
    return np.minimum(a, b) - h * h * k * 0.25

def ellipsoid_sdf(X, Y, Z, center, radii):
    cx, cy, cz = center
    rx, ry, rz = radii
    px, py, pz = X - cx, Y - cy, Z - cz
    k0 = np.sqrt((px / rx) ** 2 + (py / ry) ** 2 + (pz / rz) ** 2)
    k1 = np.sqrt((px / (rx * rx)) ** 2 + (py / (ry * ry)) ** 2 + (pz / (rz * rz)) ** 2)
    return (k0 * (k0 - 1.0) / np.maximum(k1, 1e-7)).astype(np.float32)

def heart_polygon():
    t = np.linspace(0.0, 2.0 * np.pi, 128, endpoint=False)
    x = 16.0 * np.sin(t) ** 3
    y = 13.0 * np.cos(t) - 5.0 * np.cos(2*t) - 2.0 * np.cos(3*t) - np.cos(4*t)
    x = x / 16.0 * 0.36
    y = (y - (y.min() + y.max()) * 0.5) / (y.max() - y.min()) * 0.385 + 0.39
    return np.stack([x, y], axis=1).astype(np.float32)

def polygon_signed_distance(X2, Y2, poly):
    dist = np.full(X2.shape, np.inf, dtype=np.float32)
    inside = np.zeros(X2.shape, dtype=bool)
    for i in range(len(poly)):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % len(poly)]
        vx, vy = x2 - x1, y2 - y1
        denom = vx * vx + vy * vy + 1e-12
        t = np.clip(((X2 - x1) * vx + (Y2 - y1) * vy) / denom, 0.0, 1.0)
        dx = X2 - (x1 + t * vx)
        dy = Y2 - (y1 + t * vy)
        dist = np.minimum(dist, np.sqrt(dx * dx + dy * dy))
        crosses = ((y1 > Y2) != (y2 > Y2)) & (X2 < (vx * (Y2 - y1) / (vy + 1e-12) + x1))
        inside ^= crosses
    return np.where(inside, -dist, dist).astype(np.float32)

def point_in_polygon(points, poly):
    x = points[:, 0]
    y = points[:, 1]
    inside = np.zeros(len(points), dtype=bool)
    for i in range(len(poly)):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % len(poly)]
        inside ^= ((y1 > y) != (y2 > y)) & (x < ((x2-x1) * (y-y1) / (y2-y1 + 1e-12) + x1))
    return inside

def make_body(out_dir: Path, source_path: Path):
    if source_path.exists():
        im = Image.open(source_path).convert("RGBA")
        alpha = np.asarray(im)[:, :, 3]
        foreground_fraction = float(np.count_nonzero(alpha > 16) / alpha.size)
        source_size = list(im.size)
        source_sha256 = hashlib.sha256(source_path.read_bytes()).hexdigest()
    else:
        foreground_fraction, source_size, source_sha256 = None, None, None

    nx, ny, nz = 152, 168, 128
    bounds = (-0.72, 0.72, -0.92, 0.92, -0.62, 0.62)
    xmin, xmax, ymin, ymax, zmin, zmax = bounds
    xs = np.linspace(xmin, xmax, nx, dtype=np.float32)
    ys = np.linspace(ymin, ymax, ny, dtype=np.float32)
    zs = np.linspace(zmin, zmax, nz, dtype=np.float32)
    X, Y, Z = np.meshgrid(xs, ys, zs, indexing="ij")
    X2, Y2 = np.meshgrid(xs, ys, indexing="ij")

    # One continuous pear/egg-shaped chick volume: broad crown, round chest,
    # softly tucked flank volumes; no adult remiges or exposed tail.
    body = ellipsoid_sdf(X, Y, Z, (0.0, -0.10, 0.0), (0.60, 0.56, 0.455))
    head = ellipsoid_sdf(X, Y, Z, (0.0, 0.35, 0.0), (0.585, 0.45, 0.44))
    chest = ellipsoid_sdf(X, Y, Z, (0.0, -0.36, -0.008), (0.50, 0.31, 0.405))
    left_flank = ellipsoid_sdf(X, Y, Z, (-0.405, -0.12, 0.018), (0.215, 0.355, 0.355))
    right_flank = ellipsoid_sdf(X, Y, Z, (0.405, -0.12, 0.018), (0.215, 0.355, 0.355))
    field = smooth_min(body, head, 0.19)
    field = smooth_min(field, chest, 0.14)
    field = smooth_min(field, left_flank, 0.105)
    field = smooth_min(field, right_flank, 0.105)

    # A true extruded heart-shaped facial volume blended into the crown.
    heart = heart_polygon()
    face2d = polygon_signed_distance(X2, Y2, heart)
    face3d = np.maximum(face2d[:, :, None], np.abs(Z + 0.448) - 0.086)
    field = smooth_min(field, face3d, 0.045)

    # Low-amplitude anisotropic stochastic relief: soft down, not scales or
    # adult feather rows. The displacement is restricted to the near-surface.
    coarse = RNG.normal(0.0, 1.0, (24, 30, 22)).astype(np.float32)
    factors = (nx / coarse.shape[0], ny / coarse.shape[1], nz / coarse.shape[2])
    noise = zoom(coarse, factors, order=3)[:nx, :ny, :nz]
    noise = gaussian_filter(noise, sigma=(1.2, 1.6, 1.0))
    noise /= max(float(noise.std()), 1e-6)
    surface_mask = np.clip(1.0 - np.abs(field) / 0.095, 0.0, 1.0)
    field = field + (0.0038 * noise * surface_mask).astype(np.float32)

    dx, dy, dz = (xs[1]-xs[0], ys[1]-ys[0], zs[1]-zs[0])
    verts, faces, normals, values = marching_cubes(
        field, level=0.0, spacing=(dx, dy, dz), allow_degenerate=False
    )
    verts += np.array([xmin, ymin, zmin], dtype=np.float32)
    verts = verts.astype(np.float32)
    faces = faces.astype(np.int32)

    # Cream-white body with a slightly warmer heart disc and subtle natural
    # shade variation. No black mask/back patch is painted onto the down.
    v = verts
    grain = (np.sin(v[:,0]*47.0 + v[:,1]*13.0) * np.cos(v[:,1]*39.0 - v[:,2]*11.0)) * 0.010
    back_warm = np.clip((v[:,2] - 0.02) / 0.55, 0.0, 1.0) * 0.012
    base = np.column_stack([
        0.925 - back_warm + grain,
        0.885 - back_warm * 0.78 + grain * 0.78,
        0.805 - back_warm * 0.55 + grain * 0.50
    ])
    face_zone = point_in_polygon(v, heart) & (v[:,2] < -0.39)
    face_glow = np.clip(1.0 - np.sqrt((v[:,0]/0.39)**2 + ((v[:,1]-0.39)/0.39)**2), 0, 1)
    face_col = np.column_stack([
        0.925 + 0.012*face_glow,
        0.865 + 0.010*face_glow,
        0.790 + 0.008*face_glow
    ])
    base[face_zone] = face_col[face_zone]
    colors = np.clip(base * 255.0, 0, 255).astype(np.uint8)
    rgba = np.column_stack([colors, np.full(len(colors), 255, dtype=np.uint8)])
    body_mesh = trimesh.Trimesh(vertices=verts, faces=faces, vertex_colors=rgba, process=False)
    body_path = out_dir / "sculpt-body.ply"
    body_mesh.export(body_path)

    # Fine curved down filaments sampled from the actual sculpt surface.
    # Each tuft is a tapered, bent 3D strand, not a stack of primitive balls.
    areas = body_mesh.area_faces
    probs = areas / max(float(areas.sum()), 1e-12)
    n_wanted = 2200
    selected_pts, selected_normals = [], []
    attempts = 0
    while len(selected_pts) < n_wanted and attempts < 8:
        batch = n_wanted * 2
        ids = RNG.choice(len(faces), size=batch, replace=True, p=probs)
        tri = verts[faces[ids]]
        r1 = np.sqrt(RNG.random(batch))
        r2 = RNG.random(batch)
        pts = (1-r1)[:,None]*tri[:,0] + (r1*(1-r2))[:,None]*tri[:,1] + (r1*r2)[:,None]*tri[:,2]
        ns = body_mesh.face_normals[ids]
        in_face = point_in_polygon(pts, heart) & (pts[:,2] < -0.405)
        eye_keepout = (pts[:,2] < -0.42) & (pts[:,1] > 0.40) & (np.abs(np.abs(pts[:,0])-0.145) < 0.095)
        valid = ~(in_face | eye_keepout)
        for p, n in zip(pts[valid], ns[valid]):
            selected_pts.append(p)
            selected_normals.append(n)
            if len(selected_pts) >= n_wanted:
                break
        attempts += 1

    hair_vertices, hair_faces, hair_colors = [], [], []
    sides = 3
    for i, (p, n) in enumerate(zip(selected_pts, selected_normals)):
        n = n / max(np.linalg.norm(n), 1e-8)
        raw = RNG.normal(size=3)
        down = np.array([0.0, -1.0, 0.0], dtype=np.float32)
        tangent = down - np.dot(down, n) * n
        tangent += 0.10 * (raw - np.dot(raw, n) * n)
        tangent -= np.dot(tangent, n) * n
        tangent /= max(np.linalg.norm(tangent), 1e-8)
        length = float(RNG.uniform(0.014, 0.028))
        width = float(RNG.uniform(0.0014, 0.0022))
        p0 = p + n * 0.0010
        p1 = p + tangent * (length * 0.48) + n * 0.004
        p2 = p + tangent * length + n * 0.001
        axis_a = np.cross(tangent, n)
        if np.linalg.norm(axis_a) < 1e-6:
            axis_a = np.cross(tangent, np.array([1.0, 0.0, 0.0]))
        axis_a /= max(np.linalg.norm(axis_a), 1e-8)
        axis_b = np.cross(tangent, axis_a)
        centers = [p0, p1, p2]
        radii = [width, width * 0.56, width * 0.025]
        base_idx = len(hair_vertices)
        warm = float(RNG.uniform(-0.012, 0.012))
        for ring, (center, radius) in enumerate(zip(centers, radii)):
            for s in range(sides):
                ang = 2.0 * math.pi * s / sides
                pos = center + radius * (math.cos(ang)*axis_a + math.sin(ang)*axis_b)
                hair_vertices.append(pos.tolist())
                shade = (0.955 + warm - 0.012*ring, 0.918 + warm*0.7 - 0.012*ring, 0.845 + warm*0.5 - 0.010*ring)
                hair_colors.append([int(np.clip(c*255,0,255)) for c in shade] + [255])
        for ring in range(2):
            a0 = base_idx + ring*sides
            b0 = base_idx + (ring+1)*sides
            for s in range(sides):
                sn = (s+1) % sides
                hair_faces.append([a0+s, a0+sn, b0+sn])
                hair_faces.append([a0+s, b0+sn, b0+s])

    hair_mesh = trimesh.Trimesh(
        vertices=np.asarray(hair_vertices, dtype=np.float32),
        faces=np.asarray(hair_faces, dtype=np.int32),
        vertex_colors=np.asarray(hair_colors, dtype=np.uint8),
        process=False
    )
    hair_path = out_dir / "soft-down-groom.ply"
    hair_mesh.export(hair_path)

    stats = {
        "run": 481,
        "method": "rounder implicit juvenile sculpt + 2,200 downward-biased tapered mesoptile filaments",
        "provider": "local CPU / Blender / NumPy / scikit-image; no paid endpoint or external model",
        "seed": SEED,
        "source_sha256": source_sha256,
        "down_strands": int(len(selected_pts)),
        "down_sides": sides,
        "source_reference": str(source_path),
        "source_image_size": source_size,
        "source_foreground_fraction": foreground_fraction,
        "grid": [nx, ny, nz],
        "bounds": list(bounds),
        "heart_disc": "extruded 2D heart SDF, smooth-unioned into crown",
        "surface_relief": "anisotropic low-amplitude stochastic displacement",
        "body_vertices": int(len(body_mesh.vertices)),
        "body_triangles": int(len(body_mesh.faces)),
        "down_vertices": int(len(hair_mesh.vertices)),
        "down_triangles": int(len(hair_mesh.faces)),
        "body_watertight": bool(body_mesh.is_watertight),
        "body_winding_consistent": bool(body_mesh.is_winding_consistent),
        "body_bytes": int(body_path.stat().st_size),
        "down_bytes": int(hair_path.stat().st_size),
        "release": "ART_UNAPPROVED_NO_RELEASE"
    }
    (out_dir / "sculpt-stats.json").write_text(json.dumps(stats, indent=2), encoding="utf-8")
    print(json.dumps(stats, indent=2))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--source", required=True)
    args = ap.parse_args()
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    make_body(out_dir, Path(args.source))

if __name__ == "__main__":
    main()
