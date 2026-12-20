"""A06 课程实验的流程示意。无需载入数据。"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import fontManager
from matplotlib.patches import Ellipse

INK, GRAY = "#142e40", "#496275"
A, B = "#106c74", "#bb4925"
fonts = {f.name for f in fontManager.ttflist}
families = ["Microsoft YaHei", "Noto Sans CJK SC", "PingFang SC", "Source Han Sans SC", "SimHei"]
font = next((f for f in families if f in fonts), None)


def draw(path):
    if not font:
        raise RuntimeError("请安装中文字体或直接使用仓库内的 paths.png。")
    plt.rcParams["font.family"] = [font, "DejaVu Sans"]
    fig = plt.figure(figsize=(13.2, 5.55), facecolor="white")
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 13.2), ylim=(0, 5.55))
    ax.axis("off")

    def text(x, y, s, size=14, color=INK, bold=False, ha="center"):
        ax.text(x, y, s, fontsize=size, color=color, weight="bold" if bold else "normal",
                va="center", ha=ha, linespacing=1.45)

    def arrow(x1, x2, y):
        ax.annotate("", xy=(x2, y), xytext=(x1, y),
                    arrowprops=dict(arrowstyle="->", lw=1.6, color="#6a8393", shrinkA=0, shrinkB=0))

    text(.34, 5.12, "测试标签何时影响模型？", 21, bold=True, ha="left")
    text(12.86, 5.1, "A06    /    随机试卷模拟", 13, GRAY, ha="right")
    ax.axhline(4.7, .026, .973, color="#ccd9df", lw=1)
    ax.add_patch(Ellipse((1.7, 2.77), 2.92, 2.16, ec=GRAY, lw=1.65, fill=False, ls=(0,(4,3))))
    text(1.7, 3.18, "共同分层划分", 15, bold=True)
    text(1.7, 2.54, "按标签保持比例\n训练 80 人，测试 80 人", 12, GRAY)
    for y, col, letter, fit, overlap in [
            (3.66, A, "A", "全表 160 人筛选", "含测试 80 人"),
            (1.86, B, "B", "训练 80 人筛选", "含测试 0 人")]:
        ax.plot([3.16,3.43,3.43], [2.77,2.77,y], color="#6a8393", lw=1.4)
        arrow(3.43,3.85,y)
        text(4.12,y,letter,18,col,True)
        ax.add_patch(Ellipse((5.82 if letter=="A" else 11.62,y), 2.65, 1.33,
                             ec=col, lw=2.3, fill=False))
        text(5.82, y+.18, fit, 14, col, True)
        text(5.82, y-.21, overlap, 12, GRAY)
        arrow(7.23,7.73,y)
        text(8.83,y+.18,"用 12 列训练",14,bold=True)
        text(8.83,y-.21,"预测 80 份测试卷",12,GRAY)
        arrow(9.93,10.22,y)
        text(11.62,y+.18,"与测试标签比对",14,col if letter=="B" else INK,True)
        text(11.62,y-.21,"答对份数 ÷ 80",12,GRAY)
    ax.axhline(.85, .026, .973, color="#ccd9df", lw=1)
    text(.35,.43,"虚线圈标出划分时共同使用标签的位置。实线圈标出划分后各流程第一次使用测试标签的位置。",12.6,GRAY,ha="left")
    fig.savefig(path, dpi=162)
    plt.close(fig)


if __name__ == "__main__":
    draw(Path(__file__).with_name("paths.png"))
