## 摘要与关键词

【本人补充 150–250 字摘要。用自己的话交代问题、两条文献路线、至少一组模拟结果和推断范围。】

关键词　高维特征筛选　数据泄漏　分层留出　评估偏差

## 1　问题与预测

如果把分组标签随机分给 160 份试卷，机器学习模型还能依靠答题情况预测分组吗？面对大量备选题目，即使没有稳定的预测信号，样本中也可能出现看似明显的组间差异。判断这种差异会不会延续到新样本，需要先追踪每一份测试卷参与过哪些计算。

【本人填写在看到本次结果前的预测、理由，以及什么结果会使自己改变原判断。已看过的预实验需要如实区分。】

## 2　检索词与纳入标准

【本人填写实际使用的平台、日期、检索式、纳入和排除理由。标明一篇自行查找并读过的论文。】

文献比较以验证样本的角色为线索。每篇文章分别记录数据与假设、选特征或选参数的步骤、性能指标、参照结果和局限。分类错误率与准确率只有在同一任务、同一批预测和相同加权方式下才能直接互换。均方误差与特征的组间差异另行讨论。

## 3　研究路线一　筛选时哪些样本可以参与

【核对 [1] 图 5、[2] 图 4A 和图 8B、[3] 的 L1.3 后按观点综合。比较置换真实数据的标签与增加噪声列各控制了什么。把原文证据和个人判断分开。】

## 4　研究路线二　验证分数能否同时用来选方案

【对照 [4] 表 1、图 3 和 [5] 图 2，说明内层和外层的工作。再用 [6] 检查没有使用标签时的评估边界。】

## 5　估计偏差的分歧与模拟检验

【本人解释至少一处方向不同的发现。请核查是否重做筛选、是否优化同一分数、训练样本量和指标分母。】

### 数据和方法

课程提供的模拟矩阵每行代表一名考生，每列代表一道题的连续得分。随机源为 1701，矩阵包含 160 行、800 列独立标准高斯特征。独立打乱 80 个 0 和 80 个 1 得到标签。按列顺序取前 p 列，从中按单因素方差分析的 F 统计量选 12 列。

在同一份数据上，以 17、29、43 分别为随机种子，按类别比例将 80 人用于训练、80 人用于测试。每轮 A、B 使用相同的训练与测试索引。A 用全部 160 人筛选，B 仅用 80 名训练者筛选。两条路线均用训练者的所选列拟合逻辑回归，并以测试集中答对的份数除以 80 计算准确率。这里用的是三次分层留出。文献中的交叉验证会让不同子集依次充当验证集，两种设计的共同问题是筛选有没有用到验证样本。

![图 1　两条模拟数据路径。虚线圈表示按标签分层。实线圈表示划分后 A 在全表筛选、B 在评分时首次使用测试标签。](paths.png)

【本人说明在默认 20、160、800 列之外选了哪一档、为什么。】

### 配对结果与逐行核对

【插入比较图】

表 1　每次测试 80 人。按同一候选数的三次划分计算均值和样本标准差，最后一列先按种子配对再求均值。

【插入结果表】

【从 results.csv 选一行写清 p、种子、两项准确率与答对份数，在 detail.csv 定位相应的两条记录，说明 b、c 各表示什么。再选一个与预期不符的细节，对照 50% 基线解释，说明三轮波动。】

## 6　小实验能说明什么

【本人比较无监督标准化与用标签筛变量分别读取什么信息，说明一种替代解释和一个能区分它的额外检查。】

三次划分共用同一份模拟矩阵和同一组标签，训练集和测试集在不同轮次间可能重叠。三轮标准差描述对划分的敏感程度，无法单独给出总体不确定性。模拟比例也不能直接说明现实任务中泄漏出现的频率。

## 7　结论

【用自己的三句话分别回答观察到什么、怎样解释、适用范围到哪里。】

## 参考文献

【只保留本人核对并在正文引用的条目，按引用次序编号，并同步证据表。】

[1] Christophe Ambroise and Geoffrey J. McLachlan. [Selection Bias in Gene Extraction on the Basis of Microarray Gene-Expression Data](https://pmc.ncbi.nlm.nih.gov/articles/PMC124442/). PNAS 99, no. 10 (2002), 6562–6566.

[2] A. Vabalas, E. Gowen, E. Poliakoff, and A. J. Casson. [Machine Learning Algorithm Validation with a Limited Sample Size](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0224365). PLOS ONE 14, no. 11 (2019), e0224365.

[3] Sayash Kapoor and Arvind Narayanan. [Leakage and the Reproducibility Crisis in Machine-Learning-Based Science](https://doi.org/10.1016/j.patter.2023.100804). Patterns 4, no. 9 (2023), 100804.

[4] Sudhir Varma and Richard Simon. [Bias in Error Estimation When Using Cross-Validation for Model Selection](https://link.springer.com/article/10.1186/1471-2105-7-91). BMC Bioinformatics 7 (2006), 91.

[5] Gavin C. Cawley and Nicola L. C. Talbot. [On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation](https://www.jmlr.org/papers/v11/cawley10a.html). Journal of Machine Learning Research 11 (2010), 2079–2107.

[6] Amit Moscovich and Saharon Rosset. [On the Cross-Validation Bias due to Unsupervised Preprocessing](https://doi.org/10.1111/rssb.12537). Journal of the Royal Statistical Society, Series B 84, no. 4 (2022), 1474–1502.

数据来源　《高维数据的分析与计算》课程 A06 题包中的模拟数据，原始文件为 data.npz。预览 CSV 只含一小部分特征。

## 附录　复现与工具说明

【填写本次运行环境】

从同目录的 lab.ipynb 开始，先保持默认档核对第 3 节，再添加一档并重启内核从头运行，保存带输出的 Notebook。逐轮数据、筛选明细、汇总、图和实验配置保存在 output 目录。文献证据见 evidence.csv。

【按实际经历核实下面的工具说明，亲自核实或否决一条建议并说明如何验证。】

使用 OpenAI Codex 辅助检查分层划分与筛选的代码逻辑，搭建运行环境，生成核验脚本、配图及写作框架，整理候选书目和文献定位。前期还使用该工具辅助撰写与本题设定不同的预实验初稿。
