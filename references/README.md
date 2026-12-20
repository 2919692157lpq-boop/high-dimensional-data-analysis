# 文献与课程资料

阅读时始终追问同一个问题。**评价某个样本的预测结果时，它的标签此前有没有影响过特征名单？**

## 两篇起步文献

| 文献 | 先读哪里 | 可用于论文的比较 |
| --- | --- | --- |
| Ambroise C, McLachlan G J. [Selection bias in gene extraction on the basis of microarray gene-expression data](https://pmc.ncbi.nlm.nih.gov/articles/PMC124442/). PNAS, 2002, 99(10), 6562–6566. [DOI](https://doi.org/10.1073/pnas.102102699) | 图 5 与讨论部分 | 作者置换类别标签，比较不同评估方法的错误率。关注基因筛选是否在每次训练中重新进行，以及忽略筛选步骤会怎样低估错误率。 |
| Vabalas A, Gowen E, Poliakoff E, Casson A J. [Machine learning algorithm validation with a limited sample size](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0224365). PLOS ONE, 2019, 14(11), e0224365. [DOI](https://doi.org/10.1371/journal.pone.0224365) | 图 4A、5A、8 及验证策略部分 | 作者用噪声数据改变候选特征数，比较筛选与验证方式。关注候选特征增多时，测得的准确率如何偏离随机水平。 |

第一篇用打乱的标签构造对照，第二篇用随机特征研究维数的影响。两篇的样本、分类器和评估指标不同，综述中先比较研究设计和偏差方向，避免直接把论文的数字放在一起排名。

[scikit-learn 的数据泄漏实例](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage)可用于检查筛选和评分顺序。它是实现参考，学术论证以原始论文为主。

## 老师发放材料后

由组长对照原件，记录资料名、版本、指定阅读章节、实验参数和交付要求。公开仓库中只放允许公开的链接和笔记。未授权公开的原件保存在 `references/local/` 或课程平台。

| 收到日期 | 资料及定位 | 新增要求 | 影响的文件与处理结果 |
| --- | --- | --- | --- |
| 待发放 | A06 配套资料 | 待确认 | 目前保留预实验，后续在当周 checkpoint 说明差异 |

继续检索时可用 `feature selection bias`、`data leakage`、`cross-validation` 和 `high-dimensional classification`。优先记录明确说明筛选发生在何时、如何评价新样本、是否有随机对照的研究。
