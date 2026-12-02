"""Smooth body-part outlines from a centerline + half-widths (Catmull-Rom -> cubic Bezier)."""
import math

def _offsets(pts, widths):
    left, right = [], []
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        if i == 0:
            dx, dy = pts[1][0] - x, pts[1][1] - y
        elif i == n - 1:
            dx, dy = x - pts[i - 1][0], y - pts[i - 1][1]
        else:
            dx, dy = pts[i + 1][0] - pts[i - 1][0], pts[i + 1][1] - pts[i - 1][1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = widths[i]
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    return left, right

def _catmull(points):
    """open Catmull-Rom spline through points -> list of bezier segments (c1, c2, end)"""
    segs = []
    p = [points[0]] + points + [points[-1]]
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        segs.append((c1, c2, p2))
    return segs

def limb(pts, widths, round_ends=True):
    """closed outline path 'd' for a tapered limb/torso along pts."""
    left, right = _offsets(pts, widths)
    d = f"M{left[0][0]:.1f} {left[0][1]:.1f}"
    for c1, c2, e in _catmull(left):
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {e[0]:.1f} {e[1]:.1f}"
    # rounded far end: quadratic cap pushed out along the limb direction
    ex, ey = pts[-1]
    dx, dy = ex - pts[-2][0], ey - pts[-2][1]
    L = math.hypot(dx, dy) or 1
    k = widths[-1] * 1.4
    d += f" Q{ex + dx / L * k:.1f} {ey + dy / L * k:.1f} {right[-1][0]:.1f} {right[-1][1]:.1f}"
    rev = list(reversed(right))
    for c1, c2, e in _catmull(rev):
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {e[0]:.1f} {e[1]:.1f}"
    sx, sy = pts[0]
    dx, dy = sx - pts[1][0], sy - pts[1][1]
    L = math.hypot(dx, dy) or 1
    k = widths[0] * (1.0 if round_ends else 0.3)
    d += f" Q{sx + dx / L * k:.1f} {sy + dy / L * k:.1f} {left[0][0]:.1f} {left[0][1]:.1f}"
    return d + " Z"

def leg(hip, knee, ankle, thigh=27, knee_w=13, calf=15, ankle_w=7):
    mid_t = ((hip[0] * 0.55 + knee[0] * 0.45), (hip[1] * 0.55 + knee[1] * 0.45))
    mid_c = ((knee[0] * 0.55 + ankle[0] * 0.45), (knee[1] * 0.55 + ankle[1] * 0.45))
    return limb([hip, mid_t, knee, mid_c, ankle], [thigh, thigh * 0.85, knee_w, calf, ankle_w])

def arm(shoulder, elbow, wrist, w=(9, 7, 6, 5)):
    mid1 = ((shoulder[0] + elbow[0]) / 2, (shoulder[1] + elbow[1]) / 2)
    return limb([shoulder, mid1, elbow, wrist], list(w))

def torso(neck, chest, waist, hip, thigh, w=(13, 29, 20, 34, 30)):
    return limb([neck, chest, waist, hip, thigh], list(w))
