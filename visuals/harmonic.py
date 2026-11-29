"""
Standing wave in a room with a wall at each end (a tube closed at both ends).

Four panels, top to bottom, all in sync:

  1. Two travelling waves: one moving right, one moving left.   (cause)
  2. Their sum: the displacement of every pocket of air.          (result)
  3. The room itself: pockets of air that only move left and right. (cause)
  4. The pressure / density change at every spot in the room.     (result)

Colours: blue wave + yellow wave = green. Green is used for everything that
is "the sum": the displacement curve, the pockets of air, the pressure curve.

The formulas (x = home position, 0 = left wall, L = right wall, t = 0..1 per cycle):

  moving right:   (A/2) * sin(k*x - 2*pi*t)
  moving left:    (A/2) * sin(k*x + 2*pi*t)
  sum:             A    * sin(k*x) * cos(2*pi*t)        with k = n*pi/L

  The sum is zero at both walls, so pockets touching a wall never move.

  pressure change ~ -(slope of displacement) = -A*k * cos(k*x) * cos(2*pi*t)

  Where neighbouring pockets move towards each other the slope is negative,
  so the air is squeezed (high pressure). Where they move apart it is
  stretched (low pressure).

Usage:
    python visuals/harmonic.py          # first harmonic
    python visuals/harmonic.py 3        # third harmonic
"""

import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

# ---- settings -------------------------------------------------------------
n = int(sys.argv[1]) if len(sys.argv) > 1 else 1  # harmonic number
L = 1.0                 # room length
COLS = 60               # pockets of air along the room
ROWS = 7                # rows (all rows move identically, they only add visibility)
FRAMES = 60             # frames per oscillation, so the GIF loops seamlessly
FPS = 24
k = n * np.pi / L
# Amplitude: pockets get strongly crowded but never pass each other.
# The steepest slope of the displacement is A*k, which we keep at 0.6.
A = 0.6 / k

# Three tracked pockets, each with its own colour (used in every panel).
if n == 1:
    fractions = [0.1, 0.5, 0.9]
else:  # near the wall, first point of maximum motion, first point of no motion
    fractions = [0.1 / n, 0.5 / n, 1.0 / n]
TRACKED = [min(COLS - 1, int(f * COLS)) for f in fractions]
TRACK_COLORS = ["#d1343f", "#7b3fa0", "#222222"]   # red, purple, black

OUT = Path(__file__).resolve().parent.parent / "docs" / "gifs" / f"harmonic_{n}.gif"

# ---- home positions (evenly spread out) -----------------------------------
x_home = (np.arange(COLS) + 0.5) * (L / COLS)      # half a gap at each wall
y_rows = np.linspace(0.15, 0.85, ROWS)
X0, Y = np.meshgrid(x_home, y_rows)


def wave_right(x, t):
    return (A / 2) * np.sin(k * x - 2 * np.pi * t)


def wave_left(x, t):
    return (A / 2) * np.sin(k * x + 2 * np.pi * t)


def displacement(x, t):
    return wave_right(x, t) + wave_left(x, t)      # = A sin(kx) cos(2 pi t)


def pressure(x, t):
    return -A * k * np.cos(k * x) * np.cos(2 * np.pi * t)


# ---- figure ---------------------------------------------------------------
BG, INK, GHOST = "#fbfaf7", "#222222", "#c9c9c9"
RIGHT_C = "#2f6fd0"     # blue
LEFT_C = "#e0b000"      # yellow
SUM_C = "#2a9d55"       # green = blue + yellow: displacement, pockets, pressure
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
fig, (ax_w, ax_d, ax_r, ax_p) = plt.subplots(
    4, 1, figsize=(8, 10), facecolor=BG,
    gridspec_kw={"height_ratios": [1, 1, 0.9, 1], "hspace": 0.55},
)
for ax in (ax_w, ax_d, ax_p, ax_r):
    ax.set_facecolor(BG)
    ax.set_xlim(-0.04, L + 0.04)

ordinal = {1: "1st", 2: "2nd", 3: "3rd"}.get(n, f"{n}th")
fig.suptitle(f"{ordinal} harmonic: room with a wall at each end", color=INK, fontsize=15, y=0.975)

x_fine = np.linspace(0, L, 400)


def style_graph(ax, title, ylim, ticks, ticklabels):
    ax.set_ylim(-ylim, ylim)
    ax.axhline(0, color=GHOST, lw=1)
    ax.set_title(title, color=INK, fontsize=11, loc="left")
    ax.set_yticks(ticks)
    ax.set_yticklabels(ticklabels)
    ax.set_xticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(colors=INK, length=0)
    # Same thick black walls as in the room panel.
    ax.add_patch(plt.Rectangle((-0.02, -ylim), 0.02, 2 * ylim, color=INK, zorder=4))
    ax.add_patch(plt.Rectangle((L, -ylim), 0.02, 2 * ylim, color=INK, zorder=4))


# 1. Two travelling waves
style_graph(ax_w, "1. Two waves travelling in opposite directions",
            A * 1.35, [-A / 2, 0, A / 2], ["← left", "0", "right →"])
(line_r,) = ax_w.plot([], [], color=RIGHT_C, lw=2.5, label="goes right")
(line_l,) = ax_w.plot([], [], color=LEFT_C, lw=2.5, label="goes left")
ax_w.legend(loc="upper right", frameon=False, fontsize=9, ncol=2, bbox_to_anchor=(1.0, 1.22))
# Tracked pockets on both waves: their two heights add up to the pocket's displacement.
marks_wr = ax_w.scatter(x_home[TRACKED], np.zeros(3), c=TRACK_COLORS, s=30, zorder=5)
marks_wl = ax_w.scatter(x_home[TRACKED], np.zeros(3), c=TRACK_COLORS, s=30, zorder=5)

# 2. Displacement (the sum)
style_graph(ax_d, "2. Their sum = displacement of each pocket of air",
            A * 1.35, [-A, 0, A], ["← left", "0", "right →"])
ax_d.plot(x_fine, displacement(x_fine, 0), color=GHOST, lw=1, ls="--")
ax_d.plot(x_fine, displacement(x_fine, 0.5), color=GHOST, lw=1, ls="--")
(curve_d,) = ax_d.plot([], [], color=SUM_C, lw=2.5)
marks_d = ax_d.scatter(x_home[TRACKED], np.zeros(3), c=TRACK_COLORS, s=55, zorder=5)

# 4. Pressure / density (a result of how the pockets in the room crowd together)
P = A * k
style_graph(ax_p, "4. Pressure (density) at each spot in the room",
            P * 1.35, [-P, 0, P], ["spread out", "normal", "squeezed"])
ax_p.plot(x_fine, pressure(x_fine, 0), color=GHOST, lw=1, ls="--")
ax_p.plot(x_fine, pressure(x_fine, 0.5), color=GHOST, lw=1, ls="--")
(curve_p,) = ax_p.plot([], [], color=SUM_C, lw=2.5)
marks_p = ax_p.scatter(x_home[TRACKED], np.zeros(3), c=TRACK_COLORS, s=55, zorder=5)

# 3. The room
ax_r.set_ylim(0, 1)
ax_r.axis("off")
ax_r.add_patch(plt.Rectangle((-0.02, -0.02), 0.02, 1.04, color=INK, clip_on=False))
ax_r.add_patch(plt.Rectangle((L, -0.02), 0.02, 1.04, color=INK, clip_on=False))
ax_r.plot([0, L], [0, 0], color=GHOST, lw=1)
ax_r.plot([0, L], [1, 1], color=GHOST, lw=1)
ax_r.set_title("3. The room: each pocket of air only moves left and right",
               color=INK, fontsize=11, loc="left")

col_colors = np.array([SUM_C] * COLS, dtype=object)
col_sizes = np.full(COLS, 18.0)
for idx, c in zip(TRACKED, TRACK_COLORS):
    col_colors[idx] = c
    col_sizes[idx] = 32
pockets = ax_r.scatter(X0.ravel(), Y.ravel(),
                       c=np.tile(col_colors, ROWS), s=np.tile(col_sizes, ROWS),
                       zorder=3, linewidths=0)

xt = x_home[TRACKED]


def update(frame):
    t = frame / FRAMES
    line_r.set_data(x_fine, wave_right(x_fine, t))
    line_l.set_data(x_fine, wave_left(x_fine, t))
    marks_wr.set_offsets(np.column_stack([xt, wave_right(xt, t)]))
    marks_wl.set_offsets(np.column_stack([xt, wave_left(xt, t)]))
    curve_d.set_data(x_fine, displacement(x_fine, t))
    marks_d.set_offsets(np.column_stack([xt, displacement(xt, t)]))
    curve_p.set_data(x_fine, pressure(x_fine, t))
    marks_p.set_offsets(np.column_stack([xt, pressure(xt, t)]))
    X = X0 + displacement(X0, t)
    pockets.set_offsets(np.column_stack([X.ravel(), Y.ravel()]))
    return line_r, line_l, marks_wr, marks_wl, curve_d, marks_d, curve_p, marks_p, pockets


anim = FuncAnimation(fig, update, frames=FRAMES, blit=True)
OUT.parent.mkdir(parents=True, exist_ok=True)
anim.save(OUT, writer=PillowWriter(fps=FPS), dpi=80, savefig_kwargs={"facecolor": BG})
print(f"saved {OUT}")
