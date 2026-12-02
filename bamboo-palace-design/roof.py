"""轻量化屋顶（第二阶段）图纸：结构布置、屋架大样、下料与竹皮排版（单位 mm）"""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

plt.rcParams["font.sans-serif"] = ["WenQuanYi Zen Hei"]
plt.rcParams["axes.unicode_minus"] = False
OUT = __file__.rsplit("/", 1)[0] + "/"

BT = 251                                  # 已建圈梁顶标高（按实测修改）
TH = math.radians(30)
TAN, COS = math.tan(TH), math.cos(TH)
Z0 = BT + 8 / COS + 126 * TAN             # 椽顶/脊顶标高 ≈333
SLOPE = 215                               # 檐口坡长
EY = SLOPE * COS                          # 檐口半宽 ≈186
EZ = Z0 - EY * TAN                        # 檐口标高 ≈225
RAFTER = round((EY - 1) / COS)            # 椽长 214
TIE_TOP = 300                             # 中屋架拉杆交点
TRUSS_X = (-225, -75, 75, 225)
COMMON_X = [s * x for s in (-1, 1) for x in (37.5, 112.5, 150, 187.5)] + [0]
HIP = math.hypot(math.hypot(75, EY), EY * TAN)
END_JACK = math.hypot(75, EY * TAN)
C2x8, C1x6, C2x2, CSK = "#8B4513", "#DAA520", "#2E8B57", "#f4d48a"


def framing():
    fig, axs = plt.subplots(1, 3, figsize=(22, 7.5), gridspec_kw={"width_ratios": [1.5, 1, 1]})
    ax = axs[0]
    ax.add_patch(Rectangle((-300, -EY), 600, 2 * EY, fc=CSK, alpha=.25, ec="k"))
    for sy in (-1, 1):
        ax.plot([-290, 290], [sy * 125] * 2, color="gray", lw=4, alpha=.5)
    for sx in (-1, 1):
        ax.plot([sx * 225] * 2, [-125, 125], color="gray", lw=4, alpha=.5)
        for sy in (-1, 1):
            ax.plot([sx * 225, sx * 300], [0, sy * EY], color=C1x6, lw=2.5)
            ax.add_patch(Rectangle((sx * 225 - 3, sy * 125 - 3), 6, 6, color="#D2691E"))
        ax.plot([sx * 225, sx * 300], [0, 0], color=C1x6, lw=2.5)
    for x in TRUSS_X:
        ax.plot([x, x], [-EY, EY], color=C2x8, lw=4)
    for x in COMMON_X:
        ax.plot([x, x], [-EY, EY], color=C1x6, lw=1.8)
    ax.plot([-225, 225], [0, 0], "k", lw=4)
    ax.add_patch(Rectangle((-200, -200 * COS), 400, 400 * COS, fill=False, ec="purple", ls=":", lw=1.8))
    for sy in (-1, 1):
        ax.add_patch(Rectangle((-200, sy * 20 * COS), 400, sy * 130 * COS, fill=False, ec="blue", ls="--", lw=1))
    ax.text(0, 196, "紫点线=4kg荷载垫投影；蓝虚线=二阶段沙袋条带（距脊20~150）", ha="center", fontsize=8)
    ax.text(-300, -205, "深棕=2×8屋架椽(4榀)  黄=1×6椽/角梁/山面椽  灰=已建圈梁  黑=正脊2×8", fontsize=8)
    for x in (-187.5, -150, -112.5):
        ax.text(x, -EY - 10, f"{x:g}", fontsize=6, ha="center")
    ax.set_title("① 屋面结构平面：屋架间距150，椽间距37.5"); ax.set_aspect("equal")
    ax.set_xlim(-320, 320); ax.set_ylim(-215, 215); ax.grid(alpha=.2)

    for ax, mid in zip(axs[1:], (True, False)):
        ax.add_patch(Rectangle((-110, 150), 220, 50, fill=False, ec="r", ls="--"))
        ax.add_patch(Polygon([(-75, 200), (75, 200), (0, 280)], fill=False, ec="m", ls="--"))
        ax.text(0, 225, "屋顶净空", color="m", ha="center", fontsize=8)
        for y in (-125, 125):
            ax.add_patch(Rectangle((y - 1, BT - 8), 2, 8, color="gray"))
            ax.add_patch(Rectangle((y - 3, 160), 6, BT - 168, color="#D2691E", alpha=.5))
        for sy in (-1, 1):
            p = [(sy * 1, Z0), (sy * EY, EZ), (sy * EY, EZ - 8 / COS), (sy * 1, Z0 - 8 / COS)]
            ax.add_patch(Polygon(p, fc=C2x8, ec="k", lw=.5))
            ax.plot([0, sy * (EY + 5)], [Z0 + .3, EZ - 5 * TAN + .3], color="orange", lw=1)
            if mid:
                ax.plot([sy * 125, 0], [BT, TIE_TOP], color=C2x2, lw=2.5)
            ax.add_patch(Polygon([(sy * 112, BT), (sy * 125, BT), (sy * 125, BT + 13)], fc="#bbb", ec="k", lw=.5))
        ax.add_patch(Rectangle((-1, Z0 - 8), 2, 8, color="k"))
        if mid:
            ax.add_patch(Rectangle((-1, TIE_TOP), 2, Z0 - 8 - TIE_TOP, color=C2x2))
            ax.add_patch(Polygon([(-10, TIE_TOP - 4), (10, TIE_TOP - 4), (0, TIE_TOP + 8)], fc="#bbb", ec="k", lw=.5))
            ax.text(8, 290, f"拉杆交点 {TIE_TOP}\n(>屋顶净空顶280)", fontsize=7, color=C2x2)
            ax.text(40, 262, "人字拉杆 2×2×134", fontsize=7, color=C2x2)
            ax.text(4, 316, "瓜柱 2×2×25", fontsize=7)
            title = "② 中屋架（x=±75，落在长墙竖杆上）"
        else:
            ax.add_patch(Rectangle((-125, BT - 8), 250, 8, color="gray", alpha=.6))
            ax.add_patch(Rectangle((-1, BT), 2, Z0 - 8 - BT, color=C2x2))
            ax.text(4, 285, "瓜柱 2×2×74", fontsize=7)
            ax.text(0, 238, "短圈梁(已建)兼下弦", ha="center", fontsize=7)
            title = "③ 端屋架（x=±225，落在柱顶）"
        ax.axhline(350, color="r", lw=1)
        ax.text(-200, 352, "限高350", color="r", fontsize=8)
        ax.text(-200, Z0 + 3, f"脊顶≈{Z0:.0f}", fontsize=8)
        ax.text(EY - 40, EZ - 25, f"檐口 y=±{EY:.0f}\nz≈{EZ:.0f}", fontsize=7)
        ax.text(-205, 160, "椽 2×8×214\n30°，坡长215\n灰三角=0.5竹皮节点板", fontsize=7)
        ax.set_title(title); ax.set_aspect("equal"); ax.set_xlim(-210, 210); ax.set_ylim(150, 360)
        ax.grid(alpha=.2)
    fig.tight_layout()
    fig.savefig(OUT + "05_屋顶结构.png", dpi=150)
    plt.close(fig)


CUT = {
    "2×8（用剩下的 3~4 根）": [[(450, "正脊"), (214, "屋架椽"), (214, "屋架椽")],
                         [(214, "屋架椽")] * 4, [(214, "屋架椽")] * 2],
    "1×6（用 6 根整根）": [[(214, "椽")] * 4] * 4
                     + [[(214, "椽")] * 2 + [(228, "角梁")] * 2,
                        [(228, "角梁")] * 2 + [(131, "山面椽")] * 2 ],
    "2×2（一层剩料拼凑）": [[(134, "人字拉杆")] * 4 + [(74, "端瓜柱")] * 2 + [(25, "中瓜柱")] * 2
                       + [(72, "椽脚垫块4×18")]],
}


def cutting():
    colors = plt.cm.tab20.colors
    fig = plt.figure(figsize=(16, 13))
    gs = fig.add_gridspec(3, 2, height_ratios=[3.2, 0.25, 2.6])
    axs = [fig.add_subplot(gs[0, :]), fig.add_subplot(gs[1, :])]
    ax = axs[0]
    i = 0
    cmap = {}
    for name, rows in [("2×8", CUT["2×8（用剩下的 3~4 根）"]), ("1×6", CUT["1×6（用 6 根整根）"]),
                       ("2×2", CUT["2×2（一层剩料拼凑）"])]:
        for j, row in enumerate(rows):
            x = 0
            ax.add_patch(Rectangle((0, i), 930, .7, fill=False, ec="k", lw=.8))
            for length, lab in row:
                c = cmap.setdefault(lab, colors[len(cmap) % 20])
                ax.add_patch(Rectangle((x, i), length, .7, fc=c, ec="k", lw=.5))
                ax.text(x + length / 2, i + .35, f"{lab}\n{length}" if length >= 60 else f"{length}",
                        ha="center", va="center", fontsize=7 if length >= 60 else 6)
                x += length
            ax.text(940, i + .35, f"余 {930 - x}" if name != "2×2" else f"共 {x}", va="center", fontsize=8, color="gray")
            ax.text(-10, i + .35, f"{name} #{j + 1}", va="center", ha="right", fontsize=9)
            i += 1
        i += .4
    ax.set_xlim(-90, 1000); ax.set_ylim(i, -.2); ax.axis("off")
    ax.set_title("屋顶竹条下料（每根 930；2×2 那行表示所需总长，可从一层剩料分段剪）", loc="left", fontsize=12)
    axs[1].axis("off")
    axs[1].text(0, .5, "椽脚垫块：2×2 剩料剪 18 块、每块长 4，粘在圈梁顶、每根 1×6 椽的正下方，"
                "补齐 2×8 屋架椽与 1×6 椽的高差（约 2.3 mm），使所有椽顶齐平。", fontsize=10, va="center", wrap=True)

    for k, (thk) in enumerate(("0.2 mm 竹皮：前后两坡", "0.5 mm 竹皮：檐口条 + 山面 + 节点板")):
        ax = fig.add_subplot(gs[2, k])
        ax.add_patch(Rectangle((0, 0), 600, 400, fill=False, ec="k", lw=1.5))
        if k == 0:
            b = 450 + 150 * 200 / 215
            x0 = (600 - b) / 2
            ax.add_patch(Polygon([(x0, 0), (x0 + b, 0), (525, 200), (75, 200)], fc=CSK, ec="k"))
            ax.add_patch(Polygon([(75, 200), (525, 200), (x0 + b, 400), (x0, 400)], fc=CSK, ec="k"))
            ax.text(300, 90, f"正坡：脊边450 / 底边{b:.0f} / 高200", ha="center", fontsize=9)
            ax.text(300, 300, f"背坡：脊边450 / 底边{b:.0f} / 高200", ha="center", fontsize=9)
            ax.annotate("", (40, 380), (560, 380), arrowprops=dict(arrowstyle="<->", color="b"))
            ax.text(300, 386, "竹纤维方向应沿此方向（与椽垂直）", color="b", ha="center", fontsize=8)
        else:
            for j in range(2):
                ax.add_patch(Rectangle((0, j * 22), 600, 20, fc="#ddd", ec="k"))
                ax.text(300, j * 22 + 10, "檐口条 600×20（两端按角梁斜切）", ha="center", va="center", fontsize=8)
            h = END_JACK
            ax.add_patch(Polygon([(5, 50), (377, 50), (191, 50 + h)], fc="#c9e4a6", ec="k"))
            ax.add_patch(Polygon([(191, 50 + h), (563, 50 + h), (377, 50)], fc="#c9e4a6", ec="k"))
            ax.text(191, 80, f"山面 底372 高{h:.0f}", ha="center", fontsize=8)
            ax.text(377, 50 + h - 30, f"山面 底372 高{h:.0f}", ha="center", fontsize=8)
            for j in range(16):
                x, y = 10 + (j % 8) * 30, 195 + (j // 8) * 30
                ax.add_patch(Polygon([(x, y), (x + 25, y), (x, y + 25)], fc="#bbb", ec="k"))
            ax.text(10, 262, "节点板 16 块（直角边25三角形）", fontsize=8)
            ax.add_patch(Rectangle((0, 290), 450, 20, fc="#eee", ec="k", ls="--"))
            ax.text(225, 300, "脊帽 450×20（可选，不贴省 2 g）", ha="center", va="center", fontsize=8)
            ax.text(270, 360, "其余留作试验件/补片", fontsize=8, color="gray")
        ax.set_xlim(-10, 610); ax.set_ylim(-10, 410); ax.set_aspect("equal")
        ax.set_title(thk + "（400×600）")
    fig.tight_layout()
    fig.savefig(OUT + "06_屋顶下料.png", dpi=130)
    plt.close(fig)


if __name__ == "__main__":
    for rows in CUT.values():
        for r in rows:
            assert sum(l for l, _ in r) <= 930, r
    assert Z0 + 0.7 < 350 and EZ > 200 and TIE_TOP < Z0 - 8 - 10
    print(f"脊顶 {Z0:.1f}  檐口 y±{EY:.1f} z{EZ:.1f}  椽 {RAFTER}  角梁 {HIP:.0f}  山面椽 {END_JACK:.0f}")
    framing(); cutting()
    print("done")
