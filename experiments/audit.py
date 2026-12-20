"""用新试卷复测相同的折内模型，并检查测试标签能否改变入选名单。"""

import csv

import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression

from figures import plot_audit
from run import DIMENSIONS, K, N, REPEATS, ROOT, SEED, as_percent, make_trial, write_csv

FIELDS = ("cv_A", "cv_B", "fresh_A", "fresh_B", "replaced_A", "replaced_B")


def select(x, y, rows):
    selector = SelectKBest(f_classif, k=K).fit(x[rows], y[rows])
    return selector.get_support(indices=True)


def audit_dimension(x, y, splits, fresh_x, fresh_y):
    # A 共用全表选出的列。B 每折重新选择。两组训练与预测代码相同。
    all_rows = slice(None)
    chosen_a = select(x, y, all_rows)
    stats = []
    for train, test in splits:
        chosen_b = select(x, y, train)
        cv, fresh, changed = [], [], []
        flipped = y.copy()
        flipped[test] = 1 - y[test]
        for columns, rows in [(chosen_a, all_rows), (chosen_b, train)]:
            model = LogisticRegression(C=1.0, max_iter=500)
            model.fit(x[np.ix_(train, columns)], y[train])
            # 同一模型分别评估原留出折与等大的新样本块，不重新训练。
            cv.append(model.score(x[np.ix_(test, columns)], y[test]))
            fresh.append(model.score(fresh_x[np.ix_(test, columns)], fresh_y[test]))
            # 只作诊断。翻转后的标签不进入原模型，也不参与上面两次评分。
            alternate = select(x, flipped, rows)
            changed.append(len(np.setdiff1d(columns, alternate)))
        if changed[1] != 0:
            raise AssertionError("B 的特征名单受到了本折测试标签的影响")
        stats.append(cv + fresh + changed)
    return np.mean(stats, axis=0)


def main():
    results = ROOT / "results"
    with (results / "trials.csv").open(encoding="utf-8") as file:
        original = {(int(r["seed"]), int(r["p"])):
                    (float(r["accuracy_A"]), float(r["accuracy_B"]))
                    for r in csv.DictReader(file)}
    rows = []
    for seed in range(SEED, SEED + REPEATS):
        x, y, splits = make_trial(seed)
        # 单独的随机数流。每份新试卷每个条件只评分一次。
        independent = np.random.default_rng([seed, 1])
        fresh_x = independent.standard_normal(x.shape)
        fresh_y = independent.integers(0, 2, size=N)
        for p in DIMENSIONS:
            values = audit_dimension(x[:, :p], y, splits, fresh_x[:, :p], fresh_y)
            np.testing.assert_allclose(values[:2], original[seed, p], rtol=0, atol=5e-7)
            if p == K:
                np.testing.assert_allclose(values[[0, 2, 4, 5]], [values[1], values[3], 0, 0])
            rows.append((seed, p, *values.round(6)))
    write_csv(results / "audit-trials.csv", ["seed", "p", *FIELDS], rows)
    summary = []
    for p in DIMENSIONS:
        values = np.array([r[2:] for r in rows if r[1] == p])
        stats = np.concatenate([values.mean(0), values[:, :4].std(0, ddof=1)])
        summary.append((p, *stats.round(6)))
        a, b, new_a, new_b = map(as_percent, stats[:4])
        print(f"p={p:4}: A {a} -> {new_a}, B {b} -> {new_b}")
    header = ["p", *FIELDS, *("sd_" + field for field in FIELDS[:4])]
    write_csv(results / "audit-summary.csv", header, summary)
    plot_audit(results / "audit.png", summary, REPEATS)


if __name__ == "__main__":
    main()
