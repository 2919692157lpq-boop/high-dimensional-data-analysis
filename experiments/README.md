# 随机试卷预实验

> **历史材料**　本页仅用于复查启动周模拟。老师的 160 行课程数据与三次分层留出请用[正式实验说明](../course/README.md)。

本实验用合成数据演示筛选偏差。试卷规模、随机种子、分类器等参数是小组起步方案，待对照老师的材料。运行不需要下载数据集。第一次接触代码时，可先看[一轮模拟导读](walkthrough.md)。

## 运行

在仓库根目录执行以下命令。Windows PowerShell 下可以直接使用虚拟环境里的解释器，无需激活。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe experiments/trace.py
.\.venv\Scripts\python.exe experiments/run.py
.\.venv\Scripts\python.exe experiments/audit.py
```

macOS 或 Linux 下将解释器路径换成 `.venv/bin/python`。如果已有依赖环境，直接使用 `python` 运行上述脚本即可。[trace.py](trace.py) 只在终端打印第一轮的答对份数和题号，可以单独运行。[run.py](run.py) 生成原始对照，[audit.py](audit.py) 读取它的逐轮结果进行复核，请按此顺序运行。本次运行使用 Python 3.13、NumPy 2.5.5、scikit-learn 1.9.1 和 Matplotlib 3.11.2。没有支持中文的字体时，脚本输出英文标注。

## 对照设计

1. 每轮模拟 200 份试卷。每道题用独立标准正态数表示得分，二分类标签独立地以 50% 概率取 0 或 1。
2. 从同一个特征矩阵取前 10、50、200、1,000、5,000 列。每轮先固定五折索引，A 和 B 使用相同的样本和测试折。划分索引不读取标签。
3. A 在交叉验证外用全部标签做单变量 F 检验，保留得分最高的 10 列。B 将 `SelectKBest` 放进 `Pipeline`，每折重新用训练样本筛选。两组都用逻辑回归，固定 `C=1`。
4. 每轮计算五个等大测试折的准确率均值。随机种子从 2026 到 2045，共 20 轮。按候选维数汇总各轮均值和样本标准差。标准差描述重复间的波动，不是置信区间。

## 两项追加检查

**固定模型，换试卷。** [audit.py](audit.py) 逐折执行筛选与拟合，让同一折内的模型先对原留出折评分，再对新生成的 40 份试卷评分。每轮新数据来自单独的随机数流 `default_rng([seed, 1])`。按原折索引将 200 份新试卷分成五个互不重叠的块。每个条件下，每份新试卷只评一次。A 和 B 使用同一批新题和标签，新试卷不参与筛选、拟合或调参。

**固定训练标签，翻转测试标签。** 逐折把 40 个测试标签改成 `1 - y`，其余数据保持原样，重做筛选。替换数为原先入选、翻转后退出的列数，取值 0 到 10。每折只做诊断，两个分数都用原名单和未翻转的标签计算。名单不变不能排除无监督预处理等其他泄漏。

## 输出与复核

| 脚本 | 产物 | 如何读 |
| --- | --- | --- |
| run | [trials.csv](../results/trials.csv) · [summary.csv](../results/summary.csv) | 每个种子和候选维数一行，另按维数汇总均值和跨轮样本标准差 |
| run | [paths.png](../results/paths.png) · [accuracy.png](../results/accuracy.png) | 首次使用当前留出标签的位置和原留出折准确率曲线 |
| audit | [audit-trials.csv](../results/audit-trials.csv) | `cv` 为原留出折，`fresh` 为新试卷，`replaced` 为每折平均退出的列数。后缀 A、B 表示流程 |
| audit | [audit-summary.csv](../results/audit-summary.csv) | 每个候选数一行。前六项是均值，`sd_` 开头的四项是 20 轮准确率的样本标准差 |
| audit | [audit.png](../results/audit.png) | 论文图 2。两个面板使用相同的纵轴范围和 50% 基线 |

准确率按 0 到 1 记录。每轮的五个测试折等大，因此平均准确率等于总答对份数除以 200。比较时先在同一轮内求差，最后对 20 轮取均值，再转换为百分点和四舍五入。不要用两个已舍入的百分数相减来核对 25.13 个百分点。

脚本自动核对三件事。

1. 显式逐折拟合得到的 A、B 原留出折准确率，与 `cross_val_score` 生成的 100 组记录逐组一致。
2. 候选数与保留数均为 10 时，A、B 在两批试卷上的配对得分分别相同，翻转后没有题目退出。
3. B 在所有 500 次折内检查中，测试标签变化都不影响特征名单。

参数有改动时，请先重新运行 `run.py`，再运行 `audit.py`。重新运行会刷新对应结果文件，请在当周 checkpoint 中写明改动及结果版本。
