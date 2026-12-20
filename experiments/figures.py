"""生成可直接用于汇报的两张图。没有中文字体时使用英文。"""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.font_manager import fontManager
from matplotlib.patches import Ellipse

FONTS = ("Microsoft YaHei", "PingFang SC", "Noto Sans CJK SC", "Source Han Sans SC", "SimHei")
available = {f.name for f in fontManager.ttflist}
chinese = next((f for f in FONTS if f in available), None)
plt.rcParams["font.family"] = [chinese, "DejaVu Sans"] if chinese else ["DejaVu Sans"]
INK, MUTED, A, B = "#152F44", "#52697A", "#B63E1F", "#00756D"


def label(zh, en):
    return zh if chinese else en


def plot_audit(path, summary, repeats):
    """同一批模型在两套试卷上评分，两个面板共用纵轴。"""
    p, a, b, fresh_a, fresh_b = np.asarray(summary).T[:5]
    fig, panels = plt.subplots(1, 2, figsize=(11, 4.7), sharey=True)
    fig.subplots_adjust(left=.075, right=.97, top=.72, bottom=.21, wspace=.12)
    fig.text(.044, .895, label("同一模型换一套试卷，高分还在吗？", "Do high scores transfer to fresh data?"),
             color=INK, fontsize=17, weight="bold")
    titles = [label("原交叉验证留出折", "Original held-out folds"),
              label("独立生成的新试卷", "Independent test samples")]
    for ax, title, sa, sb in zip(panels, titles, [a, fresh_a], [b, fresh_b]):
        ax.set_title(title, loc="left", color=INK, weight="bold", fontsize=13, pad=9)
        ax.set_xscale("log")
        ax.set_xticks(p, labels=[str(int(n)) for n in p])
        ax.set_xlim(7, 7900)
        ax.minorticks_off()
        ax.set_ylim(.435, .805)
        ax.set_yticks([.45, .50, .55, .60, .65, .70, .75, .80],
                      labels=[f"{t}%" for t in range(45, 81, 5)])
        ax.grid(axis="y", color="#E6EDF0")
        ax.axhline(.5, ls="--", lw=1.5, color=MUTED)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, labelsize=10, colors=MUTED, pad=7)
        ax.plot(p, sa, "o-", lw=2.5, color=A, ms=7, label=label("A  全表先筛", "A  All data"))
        ax.plot(p, sb, "s--", lw=2.1, color=B, ms=5, label=label("B  仅训练筛", "B  Train only"))
    handles, names = panels[0].get_legend_handles_labels()
    fig.legend(handles, names, loc="upper right", bbox_to_anchor=(.982, .979),
               ncol=2, columnspacing=1.5, frameon=False, fontsize=11)
    fig.text(.51, .055, label(f"候选特征数 p（对数刻度）    各点为 {repeats} 次重复的平均准确率，灰虚线表示 50%",
                               f"Candidate features (log scale)    Mean accuracy over {repeats} runs, baseline 50%"),
             ha="center", color=MUTED, fontsize=11)
    fig.savefig(path, dpi=160, facecolor="white")
    plt.close(fig)


def plot_paths(path):
    fig, ax = plt.subplots(figsize=(12, 3.7))
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set(xlim=(0, 12), ylim=(0, 3.7))
    ax.axis("off")
    ax.text(.35, 3.05, label("测试标签第一次出现在哪里？", "When are held-out labels first used?"),
            fontsize=19, weight="bold", color=INK)
    ax.text(11.65, 3.08, label("圆圈标出该折首次使用测试标签的步骤", "Circles mark first use in a fold"),
            ha="right", color=MUTED, fontsize=11)
    split = label("划分训练折与测试折", "Split into folds")
    predict = label("训练模型并预测", "Fit and predict")
    score = label("计算准确率", "Score accuracy")
    paths = [
        (2.15, A, "A", [label("全表筛选特征", "Select on all data"), split, predict, score], 0),
        (.85, B, "B", [split, label("仅在训练折筛选", "Select on train only"), predict, score], 3),
    ]
    for y, color, name, steps, first in paths:
        ax.text(.52, y, name, color=color, fontsize=18, weight="bold", ha="center", va="center")
        for i, step in enumerate(steps):
            x = 2.1 + i * 2.8
            if i == first:
                ax.add_patch(Ellipse((x, y), 2.25, .82, fill=False, ec=color, lw=2))
            ax.text(x, y, step, ha="center", va="center", color=color if i == first else INK,
                    fontsize=13, weight="bold" if i == first else "normal")
            if i < 3:
                ax.annotate("", xy=(x + 1.67, y), xytext=(x + 1.13, y),
                            arrowprops=dict(arrowstyle="->", lw=1.5, color=MUTED))
    fig.savefig(path, dpi=150, facecolor="white")
    plt.close(fig)


def plot_accuracy(path, summary, repeats):
    p, mean_a, mean_b, _, _ = zip(*summary)
    fig, ax = plt.subplots(figsize=(10, 5.2))
    fig.subplots_adjust(left=.095, right=.94, top=.78, bottom=.19)
    fig.text(.045, .895, label("随机标签下的测试准确率", "Test accuracy with random labels"),
             fontsize=18, weight="bold", color=INK)
    fig.text(.045, .82, label(f"预实验  /  {repeats} 次重复的均值，虚线为 50% 随机基线",
                               f"Pilot  /  Mean of {repeats} runs, dashed line: 50% chance"),
             fontsize=11, color=MUTED)
    ax.set_xscale("log")
    ax.set_xticks(p, labels=[str(n) for n in p])
    ax.minorticks_off()
    ax.set_xlabel(label("候选特征数 p（对数刻度）", "Number of candidate features (log scale)"),
                  color=INK, fontsize=12, labelpad=10)
    ax.set_ylim(.39, 1.01)
    ax.set_yticks([i / 10 for i in range(4, 11)], labels=[f"{i}0%" for i in range(4, 11)])
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, colors=MUTED, labelsize=11, pad=8)
    ax.grid(axis="y", color="#E1E9EF")
    ax.axhline(.5, color=MUTED, ls=(0, (5, 4)), lw=1.3)
    ax.plot(p, mean_a, "o-", lw=2.6, ms=8, color=A, label=label("A  全表先筛", "A  All data"))
    ax.plot(p, mean_b, "s-", lw=2.6, ms=6, color=B, label=label("B  仅训练筛", "B  Train only"))
    ax.legend(loc="upper right", bbox_to_anchor=(1.06, 1.30), frameon=False, fontsize=11)
    for series, color, dy in [(mean_a, A, 12), (mean_b, B, -20)]:
        ax.annotate(f"{series[-1]:.1%}", (p[-1], series[-1]), xytext=(0, dy),
                    textcoords="offset points", ha="center", color=color, weight="bold", fontsize=11)
    fig.savefig(path, dpi=150, facecolor="white")
    plt.close(fig)
