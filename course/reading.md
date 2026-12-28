# 六篇候选文献的核对路径

[证据表草稿](evidence-draft.csv)保留六行，顺序和本页一致。前五栏用于定位，最后一栏等本人打开原文、核实作者的说法后再写。表中概括来自 AI 辅助检索，不代表小组成员已完成阅读。

[核验任务 #1](https://github.com/2919692157lpq-boop/high-dimensional-data-analysis/issues/1) 由 luojing-lj 负责，范围为第 2 至 6 篇。每篇反馈一行，写明实读页码或图号、依据和修改建议。第 1 篇由组长核对。个人笔记和带学号的材料留在组内。

## 路线一　测试标签怎样影响被选中的列

1. [Ambroise 与 McLachlan，图 5 及讨论](https://pmc.ncbi.nlm.nih.gov/articles/PMC124442/)。找到保留 128 个基因的点，再对照 CV1IE、CV10E 和 .632+。记录每种误差估计是否重新运行基因筛选。原始类别数量是 40 和 22，不能直接套用这次实验的均衡基线。
2. [Vabalas 等，图 4A、5A 和 8B](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0224365)。先在图 4A 和 5A 找到横轴变化的量，再去图 8B 核对 50 个样本中的 40/10 划分。核对[图 8B 的图注](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0224365#pone-0224365-g008)所说的平均 t 统计量，区分它与原始均值差、分类准确率。
3. [Kapoor 与 Narayanan，L1.3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10499856/)。对照[本组流程图](paths.png)的分层、筛选、模型拟合和评分四步。分别记录每步是否使用测试标签、是否会改变入选特征。

## 路线二　验证结果还能用来决定什么

4. [Varma 与 Simon，表 1 和图 1、3](https://link.springer.com/article/10.1186/1471-2105-7-91)。只比较无信号的收缩质心分类器。定位 37.8%、50.0%、54.2% 各出自什么估计，外层留出后还有多少人参与选参数。这三个数都是文献的错误率。
5. [Cawley 与 Talbot，图 2](https://www.jmlr.org/papers/volume11/cawley10a/cawley10a.pdf#page=7)。对照期望曲线和单次曲线。找一段验证误差与真实测试误差不再同步改善的区间，核实作者如何解释准则方差的作用。
6. [Moscovich 与 Rosset，摘要和第 5.1 节](https://doi.org/10.1111/rssb.12537)。记录未读取标签的变换仍看到了哪些验证集信息、偏差方向在何种设置下改变。可用[作者公开稿](https://arxiv.org/abs/1901.08974)查找对应内容，定稿前以所用版本复核章节编号。

## 可以深入追问的一处分歧

[1] 指出忽略筛选时误差可能被压低，[4] 的一个嵌套验证例子却略高于独立测试误差。先限定同一口径为“估计错误率减去相应任务的参照错误率”。随后核对哪些步骤被纳入训练、内外层各做了什么、实际用于拟合的人数是否相同。请在原文中找依据后自己解释，不把不同任务的误差直接相减。

## 补检索记录

| 记录人 | 平台与日期 | 实际检索词或入口 | 取舍理由 |
| --- | --- | --- | --- |
| Codex 辅助 | 网页检索，2026-12-20，期刊页面与作者稿 | `"cross-validation" "unsupervised preprocessing" bias training rescaling labels Moscovich` | 选入 [6] 供核查，直接讨论无监督变换的偏差方向。期刊版与预印本只算一篇 |
| Codex 辅助 | PLOS ONE 原文，2026-12-20 | 文内查找 `Fig 8B`、`number of features` | 选入 [2] 供核查，可对比维数与验证边界。教材与工具文档留作背景，不计入六篇研究 |
| 本人 | 待填写 | 实际检索词 | 记录自找论文及至少一个排除理由 |

[2] 和 [6] 均不在题包所列五个入口中。请独立复核或替换，按实际经历登记检索平台、日期、词组与去留依据。可从[课程所列教材的 Python 版第 5 章](https://www.statlearning.com/resources-python)补充分层留出与交叉验证的区别。

## 候选书目

[1] Christophe Ambroise and Geoffrey J. McLachlan. [Selection Bias in Gene Extraction on the Basis of Microarray Gene-Expression Data](https://pmc.ncbi.nlm.nih.gov/articles/PMC124442/). PNAS 99, no. 10 (2002), 6562–6566.

[2] A. Vabalas, E. Gowen, E. Poliakoff, and A. J. Casson. [Machine Learning Algorithm Validation with a Limited Sample Size](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0224365). PLOS ONE 14, no. 11 (2019), e0224365.

[3] Sayash Kapoor and Arvind Narayanan. [Leakage and the Reproducibility Crisis in Machine-Learning-Based Science](https://doi.org/10.1016/j.patter.2023.100804). Patterns 4, no. 9 (2023), 100804.

[4] Sudhir Varma and Richard Simon. [Bias in Error Estimation When Using Cross-Validation for Model Selection](https://link.springer.com/article/10.1186/1471-2105-7-91). BMC Bioinformatics 7 (2006), 91.

[5] Gavin C. Cawley and Nicola L. C. Talbot. [On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation](https://www.jmlr.org/papers/v11/cawley10a.html). Journal of Machine Learning Research 11 (2010), 2079–2107.

[6] Amit Moscovich and Saharon Rosset. [On the Cross-Validation Bias due to Unsupervised Preprocessing](https://doi.org/10.1111/rssb.12537). Journal of the Royal Statistical Society, Series B 84, no. 4 (2022), 1474–1502.
