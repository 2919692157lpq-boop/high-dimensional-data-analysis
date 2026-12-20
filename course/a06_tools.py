"""A06 的记录与核验。只处理已有结果，代码中没有拟合器或预填结论。"""
from pathlib import Path
import json
import statistics
from math import isclose

import numpy as np
import pandas as pd

SEEDS = [17, 29, 43]
BASE = [20, 160, 800]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def n_correct(rate):
    k = round(rate * 80)
    require(0 <= k <= 80 and isclose(k / 80, rate, abs_tol=1e-10), "请核查测试集分母与准确率")
    return k


def first_pair(prediction, why, a, b):
    """只在已填写预测和理由时记录第 7 天材料，不覆盖手写文件。"""
    text = (f"# A06　随机标签也能考高分？\n\n第 7 天检查 · 模拟实验\n\n"
            f"**预测**　{prediction.strip()}\n\n**理由**　{why.strip()}\n\n"
            f"在 p = 20、种子 17 的同一次分层留出中，A 全表先筛答对 "
            f"{n_correct(a)}/80（{a:.2%}），B 仅训练筛答对 {n_correct(b)}/80（{b:.2%}）。"
            f"A 减 B 为 {(a-b)*100:+.2f} 个百分点，随机基线为 50%。\n\n"
            "记录来自 Notebook 第 3 节。完整运行后可从 output/results.csv 的 value=20、seed=17 行复核。\n")
    if prediction.strip() and why.strip():
        Path("day07.generated.md").write_text(text, encoding="utf-8")
        print("首对记录已写入 day07.generated.md，修改请另存。")
    else:
        print("预测或理由尚未记录。若已见结果，请如实说明，不补写为事前预测。")


def draw_compare(res, path):
    import matplotlib.pyplot as plt
    from matplotlib.font_manager import fontManager
    from matplotlib.ticker import PercentFormatter

    fonts = {f.name for f in fontManager.ttflist}
    cjk = next((f for f in ["Microsoft YaHei", "Noto Sans CJK SC", "PingFang SC",
                            "Source Han Sans SC", "SimHei"] if f in fonts), None)
    def t(zh, en):
        return zh if cjk else en
    with plt.rc_context({"font.family": [cjk, "DejaVu Sans"] if cjk else ["DejaVu Sans"]}):
        fig, ax = plt.subplots(figsize=(9.8, 5.4))
        fig.subplots_adjust(left=.10, right=.96, bottom=.20, top=.76)
        dark, grey = "#142e40", "#496275"
        fig.text(.045,.895, t("随机试卷上的测试准确率", "Accuracy on simulated test samples"),
                 fontsize=18, color=dark, weight="bold")
        fig.text(.045,.816, t("点为各轮得分，线为三轮均值，每轮测试 80 人。灰虚线表示 50% 随机基线。",
                             "Dots: runs. Lines: means over 3 splits. Test n = 80. Chance = 50%."),
                 fontsize=10.5, color=grey)
        ax.spines[:].set_visible(False)
        ax.tick_params(colors=grey, length=0, pad=8)
        ax.grid(axis="y", color="#deE8ec")
        ax.axhline(.5, ls="--", color=grey, lw=1.5)
        ps = np.array(sorted(res["value"].unique()))
        xx = np.arange(len(ps))
        for col, color, marker, name, dx in [
                ("A","#106c74","o",t("A  全表先筛","A  All rows"),-.045),
                ("B","#bb4925","s",t("B  仅训练筛","B  Train only"),.045)]:
            pivot = res.pivot(index="value", columns="seed", values=col).loc[ps, SEEDS]
            for j, seed in enumerate(SEEDS):
                ax.scatter(xx+dx+.022*(j-1), pivot[seed], marker=marker, facecolors="none",
                           linewidths=1.25, edgecolors=color, s=37, alpha=.7, zorder=3)
            ax.plot(xx+dx, pivot.mean(axis=1), marker=marker, ls="-" if col=="A" else "--",
                    lw=2.4, color=color, label=name, markersize=7, zorder=4)
        ax.set_xticks(xx, [str(p) for p in ps])
        ax.set_xlim(-.30,len(ps)-.70)
        low = min(.5, res[["A","B"]].min().min())
        high = max(.5, res[["A","B"]].max().max())
        ax.set_ylim(max(-.02, np.floor((low-.035)*10)/10), min(1.02,np.ceil((high+.035)*10)/10))
        ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
        ax.set_ylabel(t("测试准确率","Test accuracy"), color=grey)
        ax.set_xlabel(t("候选特征数 p（列，各档等距）","Candidate count p (even spacing)"), labelpad=10,color=grey)
        fig.legend(loc="upper right",bbox_to_anchor=(.99,.96),ncol=2,frameon=False,fontsize=11)
        fig.savefig(path,dpi=165,facecolor="white")
        return fig


def check(base=Path("."), final=False):
    """重读导出的文件，核对行数、配对、分母、明细及样本标准差。"""
    out = Path(base) / "output"
    meta = json.loads((out/"protocol.json").read_text(encoding="utf-8-sig"))
    values = meta["values"]
    require(meta["code"] == "A06" and meta["seeds"] == SEEDS, "题号或种子不符")
    allowed = [sorted(BASE+[80]),sorted(BASE+[400])]
    require(values in (allowed if final else [BASE]+allowed), "请保留默认三档，完整实验另选 80 或 400")
    extra = next((p for p in values if p not in BASE), None)
    if final:
        for k in ("prediction", "why", "observation", "limit_of_claim", "extra_reason"):
            require(bool(str(meta.get(k) or "").strip()), f"本人输入未填完，检查 {k}")
    res = pd.read_csv(out/"results.csv", encoding="utf-8-sig")
    det = pd.read_csv(out/"detail.csv", encoding="utf-8-sig")
    summary = pd.read_csv(out/"summary.csv", header=[0,1], index_col=0, encoding="utf-8-sig")
    pairs = {(p,s) for p in values for s in SEEDS}
    require(len(res)==len(pairs) and set(zip(res.value,res.seed))==pairs, "有缺失、重复或意外的配对")
    triples = {(p,s,m) for p,s in pairs for m in ["leaky","honest"]}
    require(len(det)==len(triples) and set(zip(det.value,det.seed,det.method))==triples, "明细与主表不匹配")
    require(list(summary.index)==values, "汇总档数或标签与设置不同")
    for row in det.itertuples():
        target = (160,80) if row.method=="leaky" else (80,0)
        require((row.a,row.b)==target, f"筛选行数或重叠数有误，p={row.value}, seed={row.seed}")
        n_correct(row.c)
    for col in ("A","B"):
        for rate in res[col]:
            n_correct(rate)
        for p in values:
            z = res.loc[res.value==p,col].tolist()
            for stat,func in (("mean",statistics.mean),("std",statistics.stdev),("median",statistics.median)):
                require(isclose(summary.loc[p,(col,stat)],func(z),abs_tol=1e-10),
                        f"汇总有误，p={p}, {col} {stat}")
    require((out/"compare.png").read_bytes()[:8]==b"\x89PNG\r\n\x1a\n","比较图缺失或损坏")
    return meta, res.sort_values(["value","seed"]), extra


def report(base=Path(".")):
    base = Path(base)
    info, r, extra = check(base)
    rows = ["| p（列） | A 均值 ± 样本标准差 | B 均值 ± 样本标准差 | A−B（百分点） |",
            "| ---: | ---: | ---: | ---: |"]
    pairs = ["| p | 种子 | A 答对份数 | B 答对份数 | A−B（百分点） |",
             "| ---: | ---: | ---: | ---: | ---: |"]
    for p, g in r.groupby("value"):
        a,b=g.A,g.B
        rows.append(f"| {p} | {a.mean():.2%} ± {a.std():.2%} | {b.mean():.2%} ± {b.std():.2%} | "
                    f"{(a-b).mean()*100:+.2f} |")
        for x in g.itertuples():
            pairs.append(f"| {p} | {x.seed} | {n_correct(x.A)}/80 | {n_correct(x.B)}/80 | {(x.A-x.B)*100:+.2f} |")
    tab = "\n".join(rows)
    (base/"table.generated.md").write_text(tab+"\n",encoding="utf-8")
    doc = ["# A06　模拟试卷的配对记录", "", "三次分层留出共用同一份数据。每轮测试 80 人，"
           "均值和样本标准差按种子 17、29、43 汇总。差值先按同一划分计算再平均。",""]
    if extra:
        doc += [f"自选档为 {extra} 列。"+(info.get("extra_reason") or "【补本人选择理由】"),""]
    else:
        doc += ["目前只有默认三档，增加自选档后再导出第 14 天材料。",""]
    doc += ["![两条路线的测试准确率](output/compare.png)", "", tab, "", "## 逐轮核对", "", *pairs, "",
            "同一 p 和种子对应 output/results.csv 的一行及 output/detail.csv 的两行。"
            "后者的 c 列记录训练准确率，不能替代测试得分。", "",
            "## 仍未解释的问题", "", info.get("open_question") or "【请结合某一行填写自己的问题】", ""]
    (base/"day14.generated.md").write_text("\n".join(doc),encoding="utf-8")
    print("已重读导出文件并检查配对、分母、筛选重叠数、均值、样本标准差与中位数。")
    print(f"{len(r)} 行配对结果，{len(r)*2} 行明细。表格在 table.generated.md。")
    if extra and not info.get("extra_reason","").strip():
        print("请补充自选档理由。")
    return tab


if __name__ == "__main__":
    print(report(Path(__file__).resolve().parent))
