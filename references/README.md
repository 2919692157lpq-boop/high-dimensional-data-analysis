# 文献与课程资料

**评价一份试卷时，它的标签有没有提前影响特征名单？** 带着这个问题读[两篇核心论文笔记](reading-notes.md)，再按下表回到原文。序号与[小论文初稿](../paper/draft.md)的脚注一致。

## 文献对照表

这是叙述性综述的第一版书目。检索词包括“特征选择”“数据泄漏”、`feature selection bias`、`data leakage`、`cross-validation` 和 `high-dimensional classification`。优先关注能定位筛选步骤、验证边界或无信号对照的研究。第 3、4 篇按实验设计和结果对读，其余六篇按相关章节、图表或摘要核对，尚未进行系统检索或效应量合并。

| 序号 | 原文与出处 | 阅读定位 | 对应段落和用途 |
| --- | --- | --- | --- |
| 1 | [影像组学中特征选择方法的应用与进展](https://www.ijmradiol.ac.cn/CN/10.19300/j.2024.Z21384)<br>王静霄、胡玲静、韩文静、武悦茗，国际医学放射学杂志 47 卷 6 期（2024），730–735 | 第 1.1、2.3 节 | 第 1 节。区分过滤式、包裹式和嵌入式筛选，说明为什么按 F 统计量排序也要看训练范围。 |
| 2 | [Leakage and the Reproducibility Crisis in Machine-Learning-Based Science](https://doi.org/10.1016/j.patter.2023.100804)<br>Sayash Kapoor and Arvind Narayanan，Patterns 4, no. 9 (2023), 100804 | 泄漏分类与研究设计 | 第 1 节。界定预测时可获得的信息，把全表筛选放回数据泄漏的不同情形中。 |
| 3 | [Selection Bias in Gene Extraction on the Basis of Microarray Gene-Expression Data](https://pmc.ncbi.nlm.nih.gov/articles/PMC124442/)<br>Christophe Ambroise and Geoffrey J. McLachlan，PNAS 99, no. 10 (2002), 6562–6566 | 图 5 及讨论 | 第 2.1 节。置换标签后，忽略筛选仍会低估错误率。读图时留意原数据的类比例。 |
| 4 | [Machine Learning Algorithm Validation with a Limited Sample Size](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0224365)<br>A. Vabalas, E. Gowen, E. Poliakoff, and A. J. Casson，PLOS ONE 14, no. 11 (2019), e0224365 | 图 4A、5A 和 8B | 第 2.2 节。把候选特征数量与评分偏差联系起来，分开解释准确率和组间差异。 |
| 5 | [Data Leakage Inflates Prediction Performance in Connectome-Based Machine Learning Models](https://www.nature.com/articles/s41467-024-46150-w)<br>Matthew Rosenblatt et al.，Nature Communications 15 (2024), 1829 | 图 3 | 第 2.3 节。真实任务中偏差幅度可以不同，图中的相关系数增量不能直接换成分类准确率。 |
| 6 | [On the Cross-Validation Bias due to Unsupervised Preprocessing](https://doi.org/10.1111/rssb.12537)<br>Amit Moscovich and Saharon Rosset，Journal of the Royal Statistical Society, Series B 84, no. 4 (2022), 1474–1502 | 摘要及预处理示例 | 第 2.3 节。无监督预处理也可能影响验证误差，标签翻转不能排除所有泄漏。 |
| 7 | [On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation](https://www.jmlr.org/papers/v11/cawley10a.html)<br>Gavin C. Cawley and Nicola L. C. Talbot，Journal of Machine Learning Research 11 (2010), 2079–2107 | 摘要及模型选择准则 | 第 3.2 节。验证分数也有随机波动，反复按同一分数挑方案可能放大偏差。 |
| 8 | [Bias in Error Estimation When Using Cross-Validation for Model Selection](https://link.springer.com/article/10.1186/1471-2105-7-91)<br>Sudhir Varma and Richard Simon，BMC Bioinformatics 7 (2006), 91 | 表 1 和图 3 | 第 3.2 节。需要选参数时，用外层评估包含内层选择在内的整个过程。 |

[scikit-learn 的数据泄漏实例](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage)可用于检查筛选和评分顺序。它是实现参考，学术论证以原始论文为主。

## 课程资料与版本

由组长对照原件，记录资料名、版本、指定阅读章节、实验参数和交付要求。公开仓库中只放允许公开的链接和笔记。未授权公开的原件保存在 `references/local/` 或课程平台。

| 收到日期 | 资料及定位 | 新增要求 | 影响的文件与处理结果 |
| --- | --- | --- | --- |
| 2026-12-20 | A06 任务书第 2–4 页、论文模板及 Notebook | 两条研究路线、六行证据、分层留出与三次检查 | [正式文献清单](../course/reading.md)、[实验说明](../course/README.md)、[交付检查](../checkpoints/course.md) |
