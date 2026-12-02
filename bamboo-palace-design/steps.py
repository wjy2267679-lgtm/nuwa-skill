"""屋顶分步搭建图：每一步红色=本步新装构件，彩色=已装屋顶构件，灰色=已建第一层（单位 mm）"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from roof import BT, Z0, EY, EZ, COS, TAN, TIE_TOP, COMMON_X, C2x8, C1x6, C2x2, CSK, OUT

plt.rcParams["font.sans-serif"] = ["WenQuanYi Zen Hei"]
plt.rcParams["axes.unicode_minus"] = False
SIN = TAN * COS
RB = BT - 4                                # 圈梁中线

FLOOR = []
for sx in (-1, 1):
    for sy in (-1, 1):
        FLOOR.append(((sx * 225, sy * 125, 13), (sx * 225, sy * 125, BT - 8)))
        FLOOR.append(((sx * 75, sy * 125, 13), (sx * 75, sy * 125, BT - 8)))
    FLOOR.append(((sx * 225, -125, RB), (sx * 225, 125, RB)))
for sy in (-1, 1):
    FLOOR.append(((-290, sy * 125, RB), (290, sy * 125, RB)))


def rafter(x, sy):
    return ((x, sy * 1, Z0), (x, sy * EY, EZ))


G = {
    "mid_truss": ([rafter(x, s) for x in (-75, 75) for s in (-1, 1)]
                  + [((x, s * 125, BT), (x, 0, TIE_TOP)) for x in (-75, 75) for s in (-1, 1)]
                  + [((x, 0, TIE_TOP), (x, 0, Z0 - 8)) for x in (-75, 75)]),
    "end_truss": ([rafter(x, s) for x in (-225, 225) for s in (-1, 1)]
                  + [((x, 0, BT), (x, 0, Z0 - 8)) for x in (-225, 225)]),
    "ridge": [((-225, 0, Z0 - 4), (225, 0, Z0 - 4))],
    "common": [rafter(x, s) for x in COMMON_X for s in (-1, 1)],
    "hip": [((s * 225, 0, Z0), (s * 300, t * EY, EZ)) for s in (-1, 1) for t in (-1, 1)],
    "jack": [((s * 225, 0, Z0), (s * 300, 0, EZ)) for s in (-1, 1)],
}
WIDTH = {"mid_truss": 3, "end_truss": 3, "ridge": 4, "common": 1.6, "hip": 1.6, "jack": 1.6}
COLOR = {"mid_truss": C2x8, "end_truss": C2x8, "ridge": "k", "common": C1x6, "hip": C1x6, "jack": C1x6}


def skin_main():
    s = 200
    return [[(-225, 0, Z0), (225, 0, Z0), (294.75, sy * s * COS, Z0 - s * SIN),
             (-294.75, sy * s * COS, Z0 - s * SIN)] for sy in (-1, 1)]


def skin_eave():
    return [[(-x0, sy * a * COS, Z0 - a * SIN), (x0, sy * a * COS, Z0 - a * SIN),
             (300, sy * EY, EZ), (-300, sy * EY, EZ)] for sy in (-1, 1) for a, x0 in [(195, 291)]]


def skin_end():
    return [[(s * 225, 0, Z0), (s * 300, -EY, EZ), (s * 300, EY, EZ)] for s in (-1, 1)]


SKIN = {"skin": skin_main, "eave": skin_eave, "end": skin_end}
SKIN_C = {"skin": CSK, "eave": "#c9a25a", "end": "#c9a25a"}

STEPS = [
    ("第1步 检查第一层并画线", [], ["marks"],
     "拿：卷尺、直尺、铅笔、砂纸\n"
     "做：① 量4个角和x=±75处的圈梁顶高度，应≈251（≤263即可）\n"
     "    高低差>1 mm就用砂纸磨平\n"
     "② 在前后两根长圈梁顶上画椽位线（红点）：\n"
     "    x=0、±37.5、±75、±112.5、±150、±187.5、±225"),
    ("第2步 拼中屋架2榀，立到x=±75", ["mid_truss"], [],
     "拿：2×8×214 ×4（椽）、2×2×134 ×4（人字拉杆）\n"
     "    2×2×25 ×2（瓜柱）、0.5竹皮三角节点板 ×16\n"
     "做：① 纸上画1:1屋架大样(图05②)，在桌面上拼\n"
     "② 两椽顶端留2 mm缝（夹正脊）；拉杆从椽脚斜上到z=300汇交\n"
     "③ 每榀4个节点(脊顶/拉杆交点/2个椽脚)两面贴板+竹粉胶\n"
     "    干透后立在x=±75圈梁上，椽脚外侧竹粉胶三角填角"),
    ("第3步 装端屋架（x=±225柱顶）", ["end_truss"], [],
     "拿：2×8×214 ×4（椽）、2×2×74 ×2（瓜柱）、节点板 ×8\n"
     "做：① 椽脚粘在柱顶圈梁转角+竹粉填角；椽顶留2 mm缝、两面贴板\n"
     "② 74瓜柱立在短圈梁正中，顶到椽缝下方\n"
     "③ 直尺搭4榀屋架顶，检查成一直线、一样高"),
    ("第4步 放正脊", ["ridge"], [],
     "拿：2×8×450 ×1（立放，8 mm朝上下）\n"
     "做：① 把正脊插进4榀屋架顶部的2 mm缝\n"
     "② 两端与端屋架齐平，每个交点涂胶+竹粉填角\n"
     "③ 量脊顶≈333（必须<350），干透再往下做"),
    ("第5步 装18根中间椽", ["common"], ["pads"],
     "拿：1×6×214 ×18（立放，6 mm竖起）、2×2×4垫块 ×18\n"
     "做：① 在第1步画的椽位线上先粘垫块（红点）\n"
     "② 椽上端顶住正脊侧面、下端压在垫块上；前后坡各9根\n"
     "③ 每个椽脚点竹粉胶防外推；直尺横放椽顶检查齐平"),
    ("第6步 装4根角梁", ["hip"], [],
     "拿：1×6×228 ×4\n"
     "做：① 上端斜切，粘在正脊端头侧面（x=±225）\n"
     "② 中部搭在长圈梁外挑段(x≈275)上点胶\n"
     "③ 下端悬到檐角(±300,±186)，四角高度一致"),
    ("第7步 装2根山面椽", ["jack"], [],
     "拿：1×6×131 ×2\n"
     "做：① 上端粘在正脊端头正中\n"
     "② 下端落到山面檐口中点(x=±300)，与两根角梁下端齐平\n"
     "③ 骨架完成，砂纸打平所有椽顶，称一次重量"),
    ("第8步 铺0.2竹皮屋面", [], ["skin"],
     "拿：0.2竹皮梯形 ×2（脊边450、底边590、坡长200）\n"
     "做：① 确认纤维沿屋脊方向（与椽垂直）\n"
     "② 只在椽顶和正脊顶涂细胶线，不整面涂\n"
     "③ 先对齐脊边，再往檐口方向压平；两坡在脊顶对接不叠压"),
    ("第9步 贴0.5檐口条", [], ["eave"],
     "拿：0.5竹皮 600×20 ×2\n"
     "做：① 塞在0.2竹皮底边下方搭接5 mm，粘在椽端上\n"
     "② 两端顺角梁方向斜切\n"
     "③ 量坡长≈215，檐口要直"),
    ("第10步 山面(可选)、收尾", [], ["end"],
     "拿：砂纸；规则要求封山面时才拿0.5竹皮三角 ×2\n"
     "做：① 规则允许就不封板(省~18 g)，否则贴在角梁和山面椽上\n"
     "② 磨掉胶瘤，检查总高<350、屋顶净空内无杆件\n"
     "③ 称重(目标约90~95 g)，先压2 kg再压4 kg看哪里先变形"),
]


def draw(ax, upto):
    for p, q in FLOOR:
        ax.plot(*zip(p, q), color="#999", lw=1.6)
    seen = set(k for s in STEPS[:upto] for k in s[1] + s[2])
    new = set(STEPS[upto][1] + STEPS[upto][2])
    for k, segs in G.items():
        if k in new:
            for p, q in segs:
                ax.plot(*zip(p, q), color="r", lw=WIDTH[k] + 1.2)
        elif k in seen:
            for p, q in segs:
                ax.plot(*zip(p, q), color=COLOR[k], lw=WIDTH[k])
    for k, f in SKIN.items():
        if k in new or k in seen:
            ax.add_collection3d(Poly3DCollection(f(), fc="r" if k in new else SKIN_C[k],
                                                 alpha=.55 if k in new else .4, ec="k", lw=.4))
    if "marks" in new:
        xs = sorted(set([0, 75, -75, 225, -225] + COMMON_X))
        for sy in (-1, 1):
            ax.scatter(xs, [sy * 125] * len(xs), [BT] * len(xs), color="r", s=14)
    if "pads" in new:
        for sy in (-1, 1):
            ax.scatter(COMMON_X, [sy * 125] * len(COMMON_X), [BT + 2] * len(COMMON_X), color="r", s=18, marker="s")
    ax.set_xlim(-310, 310); ax.set_ylim(-310, 310); ax.set_zlim(0, 360)
    ax.set_box_aspect((620, 620, 360), zoom=1.45)
    ax.view_init(elev=24, azim=-58)
    ax.set_axis_off()


def sheet(idx, fname):
    n = len(idx)
    rows = (n + 1) // 2
    fig = plt.figure(figsize=(16, 7.6 * rows))
    for k, i in enumerate(idx):
        ax = fig.add_subplot(rows, 2, k + 1, projection="3d")
        draw(ax, i)
        ax.set_title(STEPS[i][0], fontsize=15, color="#b00", pad=0)
        ax.text2D(0.0, -0.06, STEPS[i][3], transform=ax.transAxes, fontsize=10.5, va="top",
                  bbox=dict(fc="#fffbe8", ec="#c9a25a"))
    fig.text(.5, .995, "红色=本步新装  彩色=已装屋顶构件(棕2×8 黄1×6 黑正脊)  灰=已建第一层",
             ha="center", va="top", fontsize=12)
    fig.subplots_adjust(left=.02, right=.98, top=.96, bottom=.08, hspace=.45, wspace=.05)
    fig.savefig(OUT + fname, dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    sheet(range(0, 6), "07_屋顶分步搭建_1-6.png")
    sheet(range(6, 10), "08_屋顶分步搭建_7-10.png")
    print("done")
