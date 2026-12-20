"""只读演示第一轮的 5 折，输出答对的份数和第一折筛选前后的题号。"""

import numpy as np
from sklearn.linear_model import LogisticRegression

from audit import select
from run import DIMENSIONS, N, SEED, make_trial


def main():
    x, y, splits = make_trial(SEED)
    independent = np.random.default_rng([SEED, 1])
    fresh_x = independent.standard_normal(x.shape)
    fresh_y = independent.integers(0, 2, size=N)
    print(f"seed={SEED}, p={max(DIMENSIONS)}，题号从 1 开始")
    print("折  流程  原卷答对  新卷答对  名单替换")
    for fold, (train, test) in enumerate(splits, 1):
        flipped = y.copy()
        flipped[test] = 1 - y[test]
        for label, rows in [("A", slice(None)), ("B", train)]:
            columns = select(x, y, rows)
            model = LogisticRegression(C=1.0, max_iter=500)
            model.fit(x[train][:, columns], y[train])
            original = model.predict(x[test][:, columns])
            fresh = model.predict(fresh_x[test][:, columns])
            correct = np.count_nonzero(original == y[test])
            correct_fresh = np.count_nonzero(fresh == fresh_y[test])
            alternate = select(x, flipped, rows)
            changed = len(np.setdiff1d(columns, alternate))
            print(f"{fold:2}   {label}      {correct:2}        {correct_fresh:2}        {changed:2}")
            if fold == 1:
                print("    原名单", columns + 1)
                print("    翻转后", alternate + 1)


if __name__ == "__main__":
    main()
