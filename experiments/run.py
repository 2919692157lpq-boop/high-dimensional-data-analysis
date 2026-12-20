"""A06 预实验：用同一批随机试卷对照两种特征筛选时机。"""

import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import KFold, cross_val_score
from sklearn.pipeline import make_pipeline

from figures import plot_accuracy, plot_paths

ROOT = Path(__file__).resolve().parents[1]
N, K, FOLDS, REPEATS, SEED = 200, 10, 5, 20, 2026
DIMENSIONS = (10, 50, 200, 1000, 5000)


def compare(x, y, splits):
    model = LogisticRegression(C=1.0, max_iter=500)
    # A 故意泄漏：所有标签（含留出折）都参与了 F 检验。
    x_all = SelectKBest(f_classif, k=K).fit_transform(x, y)
    a = cross_val_score(model, x_all, y, cv=splits, scoring="accuracy",
                        error_score="raise")
    # B 在每一折重新用训练数据拟合筛选器，再变换留出折。
    pipeline = make_pipeline(SelectKBest(f_classif, k=K), model)
    b = cross_val_score(pipeline, x, y, cv=splits, scoring="accuracy",
                        error_score="raise")
    return a.mean(), b.mean()


def make_trial(seed):
    """让原预实验和独立验证共用相同的试卷、标签与分折索引。"""
    rng = np.random.default_rng(seed)
    y = rng.integers(0, 2, size=N)
    x = rng.standard_normal((N, max(DIMENSIONS)))
    # KFold 不按标签分层。每次重复内，所有维数、两条路径共用划分。
    splits = list(KFold(FOLDS, shuffle=True, random_state=seed).split(x))
    return x, y, splits


def simulate():
    rows = []
    for seed in range(SEED, SEED + REPEATS):
        x, y, splits = make_trial(seed)
        for p in DIMENSIONS:
            a, b = compare(x[:, :p], y, splits)
            if p == K and not np.isclose(a, b):
                raise AssertionError("保留全部特征时，两条路径的得分应一致")
            rows.append((seed, p, a, b))
    return rows


def write_csv(path, header, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def as_percent(rate):
    """与汇总表的小数精度及论文中的四舍五入规则一致。"""
    value = Decimal(f"{rate:.6f}") * 100
    return f'{value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)}%'


def main():
    results = ROOT / "results"
    results.mkdir(exist_ok=True)
    rows = simulate()
    summary = []
    for p in DIMENSIONS:
        scores = np.array([(a, b) for _, dim, a, b in rows if dim == p])
        a, b = scores.mean(axis=0)
        sa, sb = scores.std(axis=0, ddof=1)
        summary.append((p, a, b, sa, sb))
        print(f"p={p:4d}  A={as_percent(a)}  B={as_percent(b)}")

    write_csv(results / "trials.csv", ["seed", "p", "accuracy_A", "accuracy_B"],
              [(s, p, round(a, 6), round(b, 6)) for s, p, a, b in rows])
    write_csv(results / "summary.csv", ["p", "mean_A", "mean_B", "sd_A", "sd_B"],
              [(p, *(round(x, 6) for x in vals)) for p, *vals in summary])
    plot_accuracy(results / "accuracy.png", summary, REPEATS)
    plot_paths(results / "paths.png")


if __name__ == "__main__":
    main()
