"""Draw a reconstructed plan of one middle entrance section of a series 111-60
five-storey panel house (Pripyat), centred on flat 39, Lenina Ave 7.

Sources: the small typical-floor plan sheets in plans/111-60-*_sheet.jpg
(wall and stair positions measured off them) and the YouTube walkthrough
"Anatoly Dyatlov's apartment in Pripyat ..." (rooms, windows, balcony).
See findings/111-60_flat_reconstruction.md for how each number was got.

Run:  PYTHONIOENCODING=utf-8 python tools/draw_111_60_flat.py
Writes plans/111-60_flat_reconstruction.png
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Arc, Rectangle  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "plans" / "111-60_flat_reconstruction.png"

# Section coordinates in metres. x runs along the building (0 = party wall
# shared with the neighbouring entrance), y runs across it (0 = outer wall on
# the stair / entrance side, 9.6 = outer wall on the balcony side).
L, D = 12.0, 9.6
OUTER_T, BEARING_T, PART_T = 0.30, 0.16, 0.08
HALL_Y0, HALL_Y1 = 3.56, 5.10      # band of hall + landing, read off the sheet
SAN_Y0, SAN_Y1 = 3.50, 6.70        # bathroom/WC block depth, read off the sheet

SOLID = dict(color="black", solid_capstyle="butt")
DASH = dict(color="black", linestyle=(0, (4, 3)), solid_capstyle="butt")


def wall(ax, x0, y0, x1, y1, t, evidenced=True):
    """Draw a wall centred on the given axis segment."""
    if evidenced:
        if x0 == x1:
            ax.add_patch(Rectangle((x0 - t / 2, y0), t, y1 - y0, color="black", lw=0))
        else:
            ax.add_patch(Rectangle((x0, y0 - t / 2), x1 - x0, t, color="black", lw=0))
    else:
        ax.plot([x0, x1], [y0, y1], lw=1.6, **DASH)


def window(ax, x0, x1, y, t=OUTER_T):
    """Window in a long outer wall: white gap with a double glazing line."""
    ax.add_patch(Rectangle((x0, y - t / 2), x1 - x0, t, facecolor="white", edgecolor="black", lw=1.0))
    ax.plot([x0, x1], [y, y], color="black", lw=0.8)


def door(ax, hinge, width, along, swing, evidenced=False):
    """Door: white gap in the wall, a leaf standing open and a 90-degree arc.

    hinge: (x, y) on the wall axis. along: (dx, dy) unit vector from the hinge
    along the wall to the other jamb. swing: (dx, dy) unit vector the leaf
    opens towards.
    """
    import math
    style = SOLID if evidenced else DASH
    hx, hy = hinge
    ax_, ay_ = along
    sx, sy = swing
    ex, ey = hx + ax_ * width, hy + ay_ * width
    if ay_ == 0:
        ax.add_patch(Rectangle((min(hx, ex), hy - 0.1), width, 0.2, color="white", lw=0, zorder=3))
    else:
        ax.add_patch(Rectangle((hx - 0.1, min(hy, ey)), 0.2, width, color="white", lw=0, zorder=3))
    ax.plot([hx, hx + sx * width], [hy, hy + sy * width], lw=1.0, zorder=4, **style)
    a_w = math.degrees(math.atan2(ay_, ax_)) % 360
    a_s = math.degrees(math.atan2(sy, sx)) % 360
    t1, t2 = (a_w, a_s) if (a_s - a_w) % 360 == 90 else (a_s, a_w)
    ax.add_patch(Arc((hx, hy), 2 * width, 2 * width, theta1=t1, theta2=t2, lw=0.8, zorder=4,
                     linestyle=style.get("linestyle", "-")))


def dim(ax, x0, x1, y, text, vertical=False):
    if vertical:
        ax.annotate("", xy=(y, x0), xytext=(y, x1), arrowprops=dict(arrowstyle="<->", lw=0.8))
        ax.text(y - 0.12, (x0 + x1) / 2, text, rotation=90, ha="right", va="center", fontsize=9)
    else:
        ax.annotate("", xy=(x0, y), xytext=(x1, y), arrowprops=dict(arrowstyle="<->", lw=0.8))
        ax.text((x0 + x1) / 2, y + 0.12, text, ha="center", va="bottom", fontsize=9)


def label(ax, x, y, title, sub="", size=12, colour="black"):
    ax.text(x, y, title, ha="center", va="center", fontsize=size, fontweight="bold", color=colour)
    if sub:
        ax.text(x, y + 0.42, sub, ha="center", va="top", fontsize=8.5, color=colour, linespacing=1.25)


def draw_section(ax):
    # Outer walls (on both sheets) with window gaps.
    wall(ax, 0, 0, L, 0, OUTER_T)
    wall(ax, 0, D, L, D, OUTER_T)
    for x0, x1 in [(1.3, 2.4), (4.2, 5.3), (7.1, 8.0), (10.0, 10.9)]:
        window(ax, x0, x1, 0)
    for x0, x1 in [(0.9, 2.2), (3.1, 4.3), (7.7, 8.9), (10.3, 11.1)]:
        window(ax, x0, x1, D)
    # balcony doors next to the windows of the two balcony-side rooms
    for x0, x1 in [(4.4, 5.1), (6.9, 7.6)]:
        ax.add_patch(Rectangle((x0, D - OUTER_T / 2), x1 - x0, OUTER_T, facecolor="white", edgecolor="black", lw=1.0))

    # Party walls and bearing cross walls (read off the sheet).
    wall(ax, 0, 0, 0, D, BEARING_T)
    wall(ax, L, 0, L, D, BEARING_T)
    wall(ax, 3.6, 0, 3.6, HALL_Y0, BEARING_T)          # stair wall, left
    wall(ax, 6.0, 0, 6.0, HALL_Y0, BEARING_T)          # stair wall, right / flat wall
    wall(ax, 6.0, HALL_Y1, 6.0, D, BEARING_T)
    wall(ax, 9.6, 0, 9.6, HALL_Y0, BEARING_T)
    wall(ax, 9.6, HALL_Y1, 9.6, D, BEARING_T)

    # Partitions along the hall band (sheet shows lines; door gaps from sheet).
    wall(ax, 1.7, HALL_Y0, 2.2, HALL_Y0, PART_T)
    wall(ax, 3.0, HALL_Y0, 3.6, HALL_Y0, PART_T)
    wall(ax, 2.4, HALL_Y1, 2.9, HALL_Y1, PART_T)
    wall(ax, 3.5, HALL_Y1, 6.0, HALL_Y1, PART_T)
    wall(ax, 6.0, HALL_Y0, 6.6, HALL_Y0, PART_T)
    wall(ax, 7.5, HALL_Y0, 9.6, HALL_Y0, PART_T)
    wall(ax, 6.0, HALL_Y1, 6.8, HALL_Y1, PART_T)
    wall(ax, 7.9, HALL_Y1, 10.4, HALL_Y1, PART_T)
    wall(ax, 9.6, HALL_Y0, 10.4, HALL_Y0, PART_T)
    wall(ax, 2.4, HALL_Y1, 2.4, D, PART_T)              # kitchen / living room
    wall(ax, 0, 6.7, 1.7, 6.7, PART_T)                  # bathroom block / kitchen
    wall(ax, 10.4, 6.7, L, 6.7, PART_T)

    # Bathroom + WC blocks (drawn on the sheet as boxes against the party walls).
    for x0, x1 in [(0, 1.7), (10.4, L)]:
        ax.add_patch(Rectangle((x0, SAN_Y0), x1 - x0, SAN_Y1 - SAN_Y0, fill=False, lw=1.6, edgecolor="black"))
    # split into bath and WC: assumed
    wall(ax, 0, 5.55, 1.7, 5.55, PART_T, evidenced=False)
    wall(ax, 10.4, 5.55, L, 5.55, PART_T, evidenced=False)

    # Stair: two flights between the stair walls, half landing against the outer wall.
    for i in range(10):
        y = 0.95 + i * 0.26
        ax.plot([3.7, 4.75], [y, y], color="black", lw=0.7)
        ax.plot([4.85, 5.9], [y, y], color="black", lw=0.7)
    ax.plot([4.8, 4.8], [0.95, HALL_Y0], color="black", lw=1.2)
    ax.annotate("", xy=(4.25, 1.2), xytext=(4.25, 3.3), arrowprops=dict(arrowstyle="->", lw=0.9))
    ax.text(4.8, 0.5, "half landing", ha="center", va="center", fontsize=7.5)
    ax.text(4.8, 4.33, "floor\nlanding", ha="center", va="center", fontsize=8)

    # Balcony (projecting, one per section, split between the two flats).
    by0, by1 = D + OUTER_T / 2, D + 1.05
    ax.plot([2.3, 2.3, 9.9, 9.9], [by0, by1, by1, by0], color="black", lw=1.4)
    ax.plot([6.0, 6.0], [by0, by1], color="black", lw=1.0)
    ax.text(4.2, by1 + 0.3, "balcony (video 1:09-1:16, 3:24-3:30)", ha="center", va="top", fontsize=8.5)
    ax.text(7.9, by1 + 0.3, "balcony of the other flat", ha="center", va="top", fontsize=8.5, color="0.35")

    # Doors. Room doors at the gaps measured on the sheet; leaf directions assumed.
    door(ax, (2.2, HALL_Y0), 0.8, (1, 0), (0, -1))          # bedroom
    door(ax, (2.9, HALL_Y1), 0.6, (1, 0), (0, 1))           # living room
    door(ax, (3.6, HALL_Y0 + 0.25), 0.9, (0, 1), (-1, 0))   # flat 39 entrance (assumed)
    door(ax, (6.0, HALL_Y0 + 0.25), 0.9, (0, 1), (1, 0))    # other flat entrance (assumed)
    door(ax, (1.7, 3.8), 0.6, (0, 1), (1, 0))               # WC (assumed)
    door(ax, (1.7, 5.9), 0.6, (0, 1), (1, 0))               # bathroom (assumed)
    door(ax, (6.6, HALL_Y0), 0.8, (1, 0), (0, -1))
    door(ax, (6.8, HALL_Y1), 0.8, (1, 0), (0, 1))


def draw_labels(ax):
    red = "#b00000"
    label(ax, 1.8, 1.35, "ROOM 2 (bedroom)", "~3.4 x 3.3 m, ~11 m2\nwindow, no balcony\nvideo 1:27-2:07", colour=red)
    label(ax, 4.2, 7.1, "ROOM 1 (living)", "~3.4 x 4.3 m, ~15 m2\nwindow + balcony door\nvideo 1:09-1:26, 3:24-3:32", colour=red)
    label(ax, 1.2, 7.7, "KITCHEN", "~2.3 x 2.8 m\n~6.5 m2\nstove, sink\nvideo 2:09-2:45", size=10.5, colour=red)
    ax.text(0.85, 4.5, "WC\n3:07", ha="center", va="center", fontsize=8.5, color=red, fontweight="bold")
    ax.text(0.85, 6.15, "bath\n2:47-2:58", ha="center", va="center", fontsize=8.5, color=red, fontweight="bold")
    ax.text(2.6, 4.33, "hall\n0:51-1:07", ha="center", va="center", fontsize=8.5, color=red, fontweight="bold")
    ax.text(2.05, 5.9, "to\nkitchen", ha="center", va="center", fontsize=7, color=red)

    grey = "0.35"
    label(ax, 7.8, 1.8, "room", "~3.4 x 3.3 m", size=10, colour=grey)
    label(ax, 10.8, 1.8, "room", "~2.2 x 3.3 m", size=10, colour=grey)
    label(ax, 7.8, 7.1, "room", "~3.4 x 4.3 m", size=10, colour=grey)
    label(ax, 11.2, 8.1, "kitchen", "", size=9, colour=grey)
    ax.text(11.2, 5.1, "bath\n+ WC", ha="center", va="center", fontsize=8, color=grey)
    ax.text(8.6, 4.33, "hall", ha="center", va="center", fontsize=8.5, color=grey)
    ax.text(9.0, 6.25, "NEIGHBOUR: 3-room flat\n(not visited; outline only)", ha="center", va="center",
            fontsize=9.5, color=grey, style="italic")
    ax.text(1.8, 0.6, "FLAT 39: 2-room", ha="center", va="center", fontsize=10.5, color=red, style="italic")

    ax.text(-0.3, D / 2, "neighbouring entrance", rotation=90, fontsize=8.5, color=grey, ha="right", va="center")
    ax.text(L + 0.3, D / 2, "neighbouring entrance", rotation=90, fontsize=8.5, color=grey, ha="left", va="center")
    ax.text(L / 2, -0.95, "ENTRANCE / STAIR SIDE (long facade without the long balconies)",
            ha="center", fontsize=10.5, fontweight="bold")
    ax.text(L / 2, D + 2.0, "YARD / BALCONY SIDE (long facade with one long balcony per entrance)",
            ha="center", fontsize=10.5, fontweight="bold")


def draw_dims(ax):
    y = -1.75
    xs = [0, 3.6, 6.0, 9.6, 12.0]
    for a, b in zip(xs, xs[1:]):
        dim(ax, a, b, y, f"{b - a:.1f}")
    dim(ax, 0, L, y - 0.7, "12.0 m section (axis to axis)")
    y = D + 2.6
    xs = [0, 2.4, 6.0, 9.6, 12.0]
    for a, b in zip(xs, xs[1:]):
        dim(ax, a, b, y, f"{b - a:.1f}")
    x = L + 0.9
    ys = [0, HALL_Y0, HALL_Y1, D]
    for a, b in zip(ys, ys[1:]):
        dim(ax, a, b, x, f"{b - a:.2f}", vertical=True)
    dim(ax, 0, D, x + 0.8, "9.6 m depth", vertical=True)


def draw_key(ax):
    # scale bar
    x0, y0 = 0.0, D + 4.0
    for i in range(5):
        ax.add_patch(Rectangle((x0 + i, y0), 1, 0.18, facecolor="black" if i % 2 == 0 else "white",
                               edgecolor="black", lw=0.8))
    for i in range(6):
        ax.text(x0 + i, y0 + 0.3, str(i), ha="center", va="top", fontsize=8.5)
    ax.text(x0 + 5.3, y0 + 0.09, "m", va="center", fontsize=9)

    # legend
    lx, ly = 6.3, D + 3.8
    ax.add_patch(Rectangle((lx, ly), 0.7, 0.16, color="black"))
    ax.text(lx + 0.9, ly + 0.08, "wall read off the original typical-floor plan (small scan)", va="center", fontsize=8.5)
    ax.plot([lx, lx + 0.7], [ly + 0.55, ly + 0.55], lw=1.6, **DASH)
    ax.text(lx + 0.9, ly + 0.55, "assumed (door leaves, bath/WC split, flat entrances)", va="center", fontsize=8.5)
    ax.text(lx + 0.35, ly + 1.0, "red", color="#b00000", fontweight="bold", ha="center", va="center", fontsize=8.5)
    ax.text(lx + 0.9, ly + 1.0, "seen in the video (m:ss); sizes are estimates, +/- 0.3 m", va="center", fontsize=8.5)
    ax.text(lx + 0.35, ly + 1.45, "grey", color="0.35", fontweight="bold", ha="center", va="center", fontsize=8.5)
    ax.text(lx + 0.9, ly + 1.45, "not seen; from the sheet and the stated flat mix", va="center", fontsize=8.5)


def main():
    fig = plt.figure(figsize=(16, 14.6), dpi=100)
    fig.patch.set_facecolor("white")
    ax = fig.add_axes([0.04, 0.02, 0.92, 0.89])
    draw_section(ax)
    draw_labels(ax)
    draw_dims(ax)
    draw_key(ax)
    ax.set_xlim(-0.8, L + 2.3)
    ax.set_ylim(D + 5.9, -2.75)
    ax.set_aspect("equal")
    ax.axis("off")

    fig.text(0.5, 0.975, "Series 111-60 five-storey panel house, Pripyat: one middle entrance, typical floor",
             ha="center", fontsize=17, fontweight="bold")
    fig.text(0.5, 0.948, "RECONSTRUCTION from a video walkthrough of flat 39, Lenina Ave 7 "
             "(YouTube, channel ПОЛЕССКИЙ, 2019) "
             "+ the small 111-60-9/-12 catalogue plans.",
             ha="center", fontsize=11.5)
    fig.text(0.5, 0.928, "NOT an original drawing. Wall grid measured off a ~640 px scan; "
             "room sizes are estimates. Floor and flat side inferred from the flat number.",
             ha="center", fontsize=11.5, color="#b00000")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    # stamped across the drawing so a crop or screenshot still says what it is
    fig.text(0.47, 0.55, "RECONSTRUCTION \u2013 NOT A REAL PLAN", rotation=28, fontsize=42, color="#c00000", alpha=0.13, ha="center", va="center", weight="bold")
    fig.savefig(OUT, dpi=100, facecolor="white")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
