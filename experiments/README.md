# 随机试卷预实验

本实验用合成数据演示筛选偏差。试卷规模、随机种子、分类器等参数是小组起步方案，待对照老师的材料。运行不需要下载数据集。

## 运行

在仓库根目录执行以下命令。Windows PowerShell 下可以直接使用虚拟环境里的解释器，无需激活。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe experiments/run.py
```

macOS 或 Linux 下将解释器路径换成 `.venv/bin/python`。若已有依赖环境，直接执行 `python experiments/run.py`。本次运行使用 Python 3.13、NumPy 2.5.5、scikit-learn 1.9.1 和 Matplotlib 3.11.2。没有支持中文的字体时，脚本输出英文标注。

## 对照设计

1. 每轮模拟 200 份试卷。每道题用独立标准正态数表示得分，二分类标签独立地以 50% 概率取 0 或 1。
2. 从同一个特征矩阵取前 10、50、200、1,000、5,000 列。每轮先固定五折索引，A 和 B 使用相同的样本和测试折。划分索引不读取标签。
3. A 在交叉验证外用全部标签做单变量 F 检验，保留得分最高的 10 列。B 将 `SelectKBest` 放进 `Pipeline`，每折重新用训练样本筛选。两组都用逻辑回归，固定 `C=1`。
4. 每轮计算五个等大测试折的准确率均值。随机种子从 2026 到 2045，共 20 轮。按候选维数汇总各轮均值和样本标准差。标准差描述重复间的波动，不是置信区间。

## 输出与复核

重新运行[脚本](run.py)会刷新下面四个文件。若变更参数，保留原始提交并在当周 checkpoint 记录新版本。

| 文件 | 内容 |
| --- | --- |
| [trials.csv](../results/trials.csv) | 每个种子和候选维数一行，A、B 准确率均用 0 到 1 的小数表示 |
| [summary.csv](../results/summary.csv) | 各维数下的平均准确率和跨轮标准差 |
| [paths.png](../results/paths.png) | 测试标签首次参与计算的位置 |
| [accuracy.png](../results/accuracy.png) | 两条平均准确率曲线，横轴按对数刻度显示 |

复核时先看 `p = 10`。由于 10 列全部保留，A、B 每轮的准确率应一致，脚本会检查这一点。再看各个维数下 B 的均值是否在 50% 附近。单轮高于或低于 50% 都可能发生。
