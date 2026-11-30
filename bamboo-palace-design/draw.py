"""单檐庑殿顶宫殿竹结构模型 —— 设计图生成脚本（单位：mm，立柱 230）"""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

plt.rcParams["font.sans-serif"] = ["WenQuanYi Zen Hei"]
plt.rcParams["axes.unicode_minus"] = False
OUT = __file__.rsplit("/", 1)[0] + "/"

# ---------------- 关键尺寸（标高以底板上表面为 0）----------------
CX, CY = 225, 125                 # 柱中心（孔位 450×250）
PIER_TOP = 13                     # 柱墩顶标高（墩高 25，嵌孔 12）
COL_LEN = 230                     # 立柱长度
COL_TOP = PIER_TOP + COL_LEN      # 243
BEAM_B, BEAM_T = COL_TOP, COL_TOP + 8   # 圈梁 2×8 立放，压在柱顶：243~251
CHORD = 150                       # 下额枋标高
TH = math.radians(30)             # 屋面坡度
TAN, COS = math.tan(TH), math.cos(TH)
RIDGE = BEAM_T + 8 / COS + CY * TAN     # 椽顶脊点 ≈332.4
TOP = RIDGE + 6 / COS + 0.5             # 屋面最高点 ≈339.8
EAVE_Y, EAVE_X, RX = 175, 300, 225      # 檐口半宽、半长；正脊半长
EZ = RIDGE - EAVE_Y * TAN               # 檐口椽顶标高 ≈231.4
SCISSOR_TOP = 301                       # 中屋架人字拉杆交点
PURLINS = (20, 65, 110, 155, 198)       # 前后坡檩条（距脊坡长）
END_PURLINS = (35, 75, 115)             # 山面檩条（距脊端坡长）
END_LEN = math.hypot(EAVE_X - RX, EAVE_Y * TAN)
C_BEAM, C_COL, C_BRACE, C_ROOF, C_PIER, C_PUR = "#8B4513", "#D2691E", "#2E8B57", "#DAA520", "#555555", "#B8860B"


def rz(y):
    return RIDGE - abs(y) * TAN


def purlin_half(s):
    y = s * COS
    return y, RX + (EAVE_X - RX) * y / EAVE_Y


def end_purlin(s):
    x = RX + (EAVE_X - RX) * s / END_LEN
    return x, EAVE_Y * (x - RX) / (EAVE_X - RX)


def axo():
    fig = plt.figure(figsize=(12, 9))
    ax = fig.add_subplot(111, projection="3d")
    L = lambda p, q, c, w: ax.plot(*zip(p, q), color=c, lw=w)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * CX, sy * CY
            L((x, y, -12), (x, y, PIER_TOP), C_PIER, 7)
            L((x, y, PIER_TOP), (x, y, COL_TOP), C_COL, 4)
    box = [(-210, -110), (210, -110), (210, 110), (-210, 110)]
    for z in (0, 200):
        ax.plot([p[0] for p in box + box[:1]], [p[1] for p in box + box[:1]], z, "r--", lw=0.8)
    for p in box:
        ax.plot([p[0]] * 2, [p[1]] * 2, [0, 200], "r--", lw=0.8)
    for sy in (-1, 1):
        ax.plot([-150, 150], [sy * 75] * 2, [200, 200], "m--", lw=0.8)
    ax.plot([-150, 150], [0, 0], [280, 280], "m--", lw=0.8)
    for x in (-150, 150):
        ax.plot([x, x, x], [-75, 0, 75], [200, 280, 200], "m--", lw=0.8)
    for sy in (-1, 1):
        L((-290, sy * CY, BEAM_T), (290, sy * CY, BEAM_T), C_BEAM, 3)
        L((-CX, sy * CY, CHORD), (CX, sy * CY, CHORD), C_BRACE, 1.5)
        for x in (-75, 75):
            L((x, sy * CY, CHORD), (x, sy * CY, BEAM_B), C_BRACE, 1.5)
        for a, b in ((-225, -75), (-75, 75), (75, 225)):
            L((a, sy * CY, CHORD), (b, sy * CY, BEAM_B), C_BRACE, 1.5)
    for sx in (-1, 1):
        L((sx * CX, -CY, BEAM_T), (sx * CX, CY, BEAM_T), C_BEAM, 3)
        L((sx * CX, -CY, CHORD), (sx * CX, CY, CHORD), C_BRACE, 1.5)
        for sy in (-1, 1):
            L((sx * CX, sy * 122, CHORD), (sx * CX, 0, BEAM_B), C_BRACE, 1.5)
    for x in (-225, -75, 75, 225):
        for sy in (-1, 1):
            L((x, 0, RIDGE), (x, sy * EAVE_Y, EZ), C_BEAM, 2.5)
        if abs(x) == 225:
            L((x, 0, BEAM_T), (x, 0, RIDGE - 9), C_COL, 2)
        else:
            for sy in (-1, 1):
                L((x, sy * CY, BEAM_T), (x, 0, SCISSOR_TOP), C_BRACE, 1.5)
            L((x, 0, SCISSOR_TOP), (x, 0, RIDGE - 9), C_COL, 2)
    L((-RX, 0, RIDGE), (RX, 0, RIDGE), "k", 3)
    for sx in (-1, 1):
        for sy in (-1, 1):
            L((sx * RX, 0, RIDGE), (sx * EAVE_X, sy * EAVE_Y, EZ), C_BEAM, 2.5)
        L((sx * RX, 0, RIDGE), (sx * EAVE_X, 0, EZ), C_BEAM, 2)
    faces = []
    for sy in (-1, 1):
        faces.append([(-RX, 0, RIDGE), (RX, 0, RIDGE), (EAVE_X, sy * EAVE_Y, EZ), (-EAVE_X, sy * EAVE_Y, EZ)])
    for sx in (-1, 1):
        faces.append([(sx * RX, 0, RIDGE), (sx * EAVE_X, -EAVE_Y, EZ), (sx * EAVE_X, EAVE_Y, EZ)])
    ax.add_collection3d(Poly3DCollection(faces, alpha=0.18, facecolor=C_ROOF, edgecolor="k", lw=0.6))
    for s in PURLINS:
        y, hx = purlin_half(s)
        for sy in (-1, 1):
            ax.plot([-hx, hx], [sy * y] * 2, [rz(y) + 4] * 2, color=C_PUR, lw=1)
    ax.set_xlim(-320, 320); ax.set_ylim(-320, 320); ax.set_zlim(-20, 360)
    ax.set_box_aspect((640, 640, 380))
    ax.view_init(22, -58)
    ax.set_title("单檐庑殿顶宫殿模型 —— 结构轴测图（立柱230，屋面30°；红虚线=底层净空区，紫虚线=屋顶净空区）", fontsize=11)
    ax.set_xlabel("X 长向 (mm)"); ax.set_ylabel("Y 短向 (mm)"); ax.set_zlabel("Z 高度 (mm)")
    fig.tight_layout()
    fig.savefig(OUT + "01_轴测图.png", dpi=150)
    plt.close(fig)


def dim(ax, p, q, text, off=(0, 0)):
    ax.annotate("", p, q, arrowprops=dict(arrowstyle="<->", lw=0.7, color="blue"))
    ax.text((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], text, color="blue",
            ha="center", va="center", fontsize=8)


def elevations():
    fig, axs = plt.subplots(1, 3, figsize=(21, 7.5), gridspec_kw={"width_ratios": [1.6, 1.2, 1.4]})
    sz = lambda z: z + 6 / COS + 0.5   # 屋面表面
    ax = axs[0]
    ax.add_patch(Rectangle((-330, -12), 660, 12, color="#ccc"))
    ax.add_patch(Rectangle((-210, 0), 420, 200, fill=False, ec="r", ls="--"))
    for x in (-CX, CX):
        ax.add_patch(Rectangle((x - 5, -12), 10, 25, color=C_PIER))
        ax.add_patch(Rectangle((x - 3, PIER_TOP), 6, COL_LEN, color=C_COL))
    ax.add_patch(Rectangle((-290, BEAM_B), 580, 8, color=C_BEAM))
    ax.plot([-222, 222], [CHORD] * 2, color=C_BRACE, lw=2)
    for x in (-75, 75):
        ax.plot([x, x], [CHORD, BEAM_B], color=C_BRACE, lw=2)
    for a, b in ((-225, -75), (-75, 75), (75, 225)):
        ax.plot([a, b], [CHORD, BEAM_B], color=C_BRACE, lw=2)
    ax.add_patch(Polygon([(-EAVE_X, sz(EZ)), (EAVE_X, sz(EZ)), (RX, TOP), (-RX, TOP)], fc=C_ROOF, ec="k", alpha=.6))
    ax.axhline(350, color="r", lw=1); ax.text(-320, 353, "限高 350", color="r", fontsize=9)
    ax.axhline(200, color="r", lw=.6, ls=":")
    dim(ax, (-CX, -40), (CX, -40), "柱距 450", (0, -10))
    dim(ax, (-RX, 365), (RX, 365), "正脊 450", (0, 8))
    dim(ax, (-EAVE_X, 215), (EAVE_X, 215), "檐口 600", (0, -8))
    dim(ax, (-260, PIER_TOP), (-260, COL_TOP), "立柱 230", (-22, 0))
    dim(ax, (310, 0), (310, BEAM_T), f"{BEAM_T:.0f}", (14, 0))
    dim(ax, (310, BEAM_T), (310, TOP), f"≈{TOP - BEAM_T:.0f}", (14, 0))
    ax.text(318, TOP, f"最高点≈{TOP:.0f}", fontsize=8)
    ax.text(0, 100, "底层净空区 420×220×200", color="r", ha="center", fontsize=9)
    ax.text(0, 182, f"圈梁底 {BEAM_B} > 200，余量 {BEAM_B - 200}", color="r", ha="center", fontsize=8)
    ax.text(-200, 160, "下额枋/斜撑 2×2", color=C_BRACE, fontsize=8)
    ax.set_title("① 正立面（长边）"); ax.set_aspect("equal"); ax.set_xlim(-340, 360); ax.set_ylim(-60, 390)

    ax = axs[1]
    ax.add_patch(Rectangle((-200, -12), 400, 12, color="#ccc"))
    ax.add_patch(Rectangle((-110, 0), 220, 200, fill=False, ec="r", ls="--"))
    ax.add_patch(Polygon([(-75, 200), (75, 200), (0, 280)], fill=False, ec="m", ls="--"))
    for y in (-CY, CY):
        ax.add_patch(Rectangle((y - 5, -12), 10, 25, color=C_PIER))
        ax.add_patch(Rectangle((y - 3, PIER_TOP), 6, COL_LEN, color=C_COL))
    ax.add_patch(Rectangle((-125, BEAM_B), 250, 8, color=C_BEAM, alpha=.6))
    for sy in (-1, 1):
        ax.plot([0, sy * EAVE_Y], [RIDGE, EZ], color=C_BEAM, lw=4)
        ax.plot([0, sy * EAVE_Y], [sz(RIDGE), sz(EZ)], color=C_PUR, lw=1, ls=":")
        ax.plot([sy * CY, 0], [BEAM_T, SCISSOR_TOP], color=C_BRACE, lw=2, ls="-.")
        ax.plot([sy * 122, 0], [CHORD, BEAM_B], color=C_BRACE, lw=1.2, alpha=.5)
    ax.plot([-122, 122], [CHORD] * 2, color=C_BRACE, lw=1.2, alpha=.5)
    ax.plot([0, 0], [BEAM_T, RIDGE - 9], color=C_COL, lw=3)
    ax.axhline(350, color="r", lw=1)
    dim(ax, (-CY, -40), (CY, -40), "柱距 250", (0, -10))
    dim(ax, (-EAVE_Y, 215), (EAVE_Y, 215), "檐宽 350", (0, -8))
    ax.text(5, 318, "← 端屋架脊瓜柱 3×3 (73)", fontsize=7)
    ax.text(40, 292, "中屋架人字拉杆 2×2\n(点划线，交点301，避让屋顶净空)", color=C_BRACE, fontsize=7)
    ax.text(0, 225, "屋顶净空", color="m", fontsize=8, ha="center")
    ax.text(-190, 356, "30°屋面，椽 2×8 立放，坡长 202", fontsize=8)
    ax.set_title("② 横剖面（屋架）"); ax.set_aspect("equal"); ax.set_xlim(-205, 205); ax.set_ylim(-60, 390)

    ax = axs[2]
    ax.add_patch(Rectangle((-210, -110), 420, 220, fill=False, ec="r", ls="--"))
    ax.add_patch(Rectangle((-200, -190 * COS), 400, 380 * COS, fill=False, ec="purple", ls=":", lw=1.8))
    ax.text(0, 205, "紫点线=4kg荷载垫 400×400 在30°坡面上的平面投影", color="purple", ha="center", fontsize=8)
    ax.add_patch(Rectangle((-EAVE_X, -EAVE_Y), 2 * EAVE_X, 2 * EAVE_Y, fc=C_ROOF, alpha=.25, ec="k"))
    for sx in (-1, 1):
        for sy in (-1, 1):
            ax.plot([sx * RX, sx * EAVE_X], [0, sy * EAVE_Y], color=C_BEAM, lw=2)
            ax.add_patch(Rectangle((sx * CX - 3, sy * CY - 3), 6, 6, color=C_COL))
            ax.plot([sx * CX, sx * (CX - 40)], [sy * (CY - 40), sy * CY], color=C_BRACE, lw=1.5)
        ax.plot([sx * RX, sx * EAVE_X], [0, 0], color=C_BEAM, lw=1.5)
        for s in END_PURLINS:
            x, h = end_purlin(s)
            ax.plot([sx * x] * 2, [-h, h], color=C_PUR, lw=.8)
    ax.plot([-RX, RX], [0, 0], "k", lw=3)
    for x in (-225, -75, 75, 225):
        ax.plot([x, x], [-EAVE_Y, EAVE_Y], color=C_BEAM, lw=1.5)
    for s in PURLINS:
        y, hx = purlin_half(s)
        for sy in (-1, 1):
            ax.plot([-hx, hx], [sy * y] * 2, color=C_PUR, lw=.8)
    for sy in (-1, 1):
        ax.plot([-290, 290], [sy * CY] * 2, color=C_BEAM, lw=1, ls="--")
    dim(ax, (-EAVE_X, -195), (EAVE_X, -195), "檐长 600", (0, -10))
    dim(ax, (320, -EAVE_Y), (320, EAVE_Y), "350", (14, 0))
    ax.text(0, 8, "正脊", ha="center", fontsize=8)
    ax.text(-290, 132, "圈梁(虚线)外挑至±290 托角梁", fontsize=7)
    ax.set_title("③ 屋面平面（椽、角梁、檩条、角撑）"); ax.set_aspect("equal"); ax.set_xlim(-340, 350); ax.set_ylim(-225, 225)
    for a in axs:
        a.grid(alpha=.25)
    fig.tight_layout()
    fig.savefig(OUT + "02_立面剖面平面.png", dpi=150)
    plt.close(fig)


P = [(25, "墩")]
CUT = {
    "1×6 (10根)": [[(465, "正坡檩1"), (320, "山面檩C")], [(465, "背坡檩1"), (320, "山面檩C")],
                   [(498, "正坡檩2"), (210, "山面檩B")], [(498, "背坡檩2"), (210, "山面檩B")],
                   [(532, "正坡檩3"), (100, "山面檩A")], [(532, "背坡檩3"), (100, "山面檩A")],
                   [(565, "正坡檩4")] + [(25, "墩包片")] * 8, [(565, "背坡檩4")] + [(25, "墩包片")] * 8,
                   [(597, "正坡檐檩")], [(597, "背坡檐檩")]],
    "2×8 (6根)": [[(580, "长圈梁"), (250, "短圈梁")],
                  [(580, "长圈梁"), (250, "短圈梁")],
                  [(450, "正脊"), (220, "角梁"), (205, "椽")],
                  [(205, "椽")] * 4,
                  [(205, "椽")] * 3 + [(220, "角梁")],
                  [(220, "角梁"), (220, "角梁"), (130, "山面中椽"), (130, "山面中椽")]],
    "3×3 (5根)": [[(230, "立柱肢")] * 4] * 4
                 + [[(25, "墩芯")] * 16 + [(73, "端瓜柱"), (73, "端瓜柱"), (23, "中瓜柱"), (23, "中瓜柱")]],
    "2×2 (5根)": [[(444, "长下额枋"), (444, "长下额枋")],
                  [(244, "短下额枋"), (244, "短下额枋"), (176, "长墙斜撑"), (176, "长墙斜撑"), (60, "角撑")],
                  [(176, "长墙斜撑")] * 4 + [(92, "竖杆"), (92, "竖杆")],
                  [(153, "短墙斜撑")] * 4 + [(135, "人字拉杆"), (92, "竖杆"), (60, "角撑")],
                  [(135, "人字拉杆")] * 3 + [(92, "竖杆"), (60, "角撑"), (60, "角撑")]],
}


def cutting():
    colors = plt.cm.tab20.colors
    fig, axs = plt.subplots(4, 1, figsize=(16, 22), gridspec_kw={"height_ratios": [10, 6, 5, 5]})
    for ax, (name, rows) in zip(axs, CUT.items()):
        cmap = {}
        for i, row in enumerate(rows):
            x = 0
            ax.add_patch(Rectangle((0, i), 930, .7, fill=False, ec="k", lw=.8))
            for length, lab in row:
                c = cmap.setdefault(lab, colors[len(cmap) % 20])
                ax.add_patch(Rectangle((x, i), length, .7, fc=c, ec="k", lw=.5))
                ax.text(x + length / 2, i + .35, f"{lab}\n{length}" if length >= 60 else f"{length}",
                        ha="center", va="center", fontsize=7 if length >= 60 else 5)
                x += length
            ax.text(940, i + .35, f"余 {930 - x}", va="center", fontsize=8, color="gray")
            ax.text(-10, i + .35, f"#{i + 1}", va="center", ha="right", fontsize=9)
        ax.set_xlim(-40, 1000); ax.set_ylim(len(rows) + .1, -.2); ax.axis("off")
        ax.set_title(f"竹条 {name} 下料排版（每根 930 mm，单位 mm）", loc="left", fontsize=12)
    fig.tight_layout()
    fig.savefig(OUT + "03_竹条下料排版.png", dpi=130)
    plt.close(fig)


def paper():
    fig, axs = plt.subplots(1, 2, figsize=(16, 6))
    for ax, (thk, slope) in zip(axs, (("0.5 mm 竹皮", "正坡"), ("0.2 mm 竹皮", "背坡"))):
        ax.add_patch(Rectangle((0, 0), 600, 400, fill=False, ec="k", lw=1.5))
        ax.add_patch(Polygon([(0, 0), (600, 0), (525, 205), (75, 205)], fc="#f4d48a", ec="k"))
        ax.text(300, 90, f"{slope}屋面（梯形）\n下底600 上底450 高205", ha="center", fontsize=10)
        ax.add_patch(Polygon([(5, 212), (355, 212), (180, 342)], fc="#c9e4a6", ec="k"))
        ax.text(180, 245, "山面（三角形）底350 高130", ha="center", fontsize=9)
        for j, x0 in enumerate((5, 270)):
            ax.add_patch(Rectangle((x0, 372), 260, 20, fc="#bbb", ec="k"))
        ax.text(140, 382, "脊帽 20×260 ×2" if thk.startswith("0.5") else "备用补片 20×260 ×2",
                fontsize=8, ha="center", va="center")
        if thk.startswith("0.5"):
            for i in range(8):
                ax.add_patch(Rectangle((365 + (i % 4) * 45, 215 + (i // 4) * 45), 40, 40, fc="#ddd", ec="k"))
            ax.text(445, 203, "节点板 8块 40×40", fontsize=8, ha="center", va="top")
            for i in range(4):
                ax.add_patch(Rectangle((365 + (i % 2) * 90, 310 + (i // 2) * 28), 80, 25, fc="#ccc", ec="k"))
            ax.text(560, 330, "柱墩\n包皮\n80×25\n×4", fontsize=7)
        ax.set_xlim(-10, 610); ax.set_ylim(-10, 410); ax.set_aspect("equal")
        ax.set_title(f"{thk}（400×600）裁剪排版")
    fig.tight_layout()
    fig.savefig(OUT + "04_竹皮裁剪排版.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    for rows in CUT.values():
        for r in rows:
            assert sum(l for l, _ in r) <= 930, r
    assert BEAM_B > 200 and TOP < 350
    print(f"柱顶 {COL_TOP}  圈梁 {BEAM_B}~{BEAM_T}  脊 {RIDGE:.1f}  最高点 {TOP:.1f}  檐口 {EZ:.1f}")
    axo(); elevations(); cutting(); paper()
    print("done")
