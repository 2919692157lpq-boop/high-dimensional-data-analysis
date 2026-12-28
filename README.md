# A06　随机标签也能考高分？

《高维数据的分析与计算》课程文献综述，研究高维筛选中的数据泄漏。假设每份试卷的分组标签是随机的，哪些环节可能让模型看起来能预测分组？

**已收到课程题包。** [打开正式实验说明](course/README.md) · [下载两页核对单](course/A06-guide.pdf) · [查看三次检查安排](checkpoints/course.md)

[六篇文献定位](course/reading.md) · [证据表草稿](course/evidence-draft.csv) · [论文框架](course/paper-body.md) · [汇报 PPT](slides/README.md) · [90 秒答辩](defense/README.md) · [个人贡献](CONTRIBUTIONS.md)

## 课程实验

在同一份 160 人、800 列的模拟试卷上比较两条流程。每次按标签比例分为 80 人训练和 80 人测试，两组各选 12 列，再用同样的训练样本拟合逻辑回归。评分为答对的测试份数除以 80，随机基线为 50%。

![首先按标签分层，随后 A 在筛选时使用测试标签，B 在评分时使用](course/paths.png)

**注意分层与筛选的区别。** 题包用 `stratify=y` 控制两组的类别比例。划分后，A 用 160 人选特征，测试标签会影响哪些列入选。B 仅用训练的 80 人选特征，预测完才拿测试标签评分。

| 条件 | 正式课程设置 |
| --- | --- |
| 候选数 | 默认 20、160、800 列，另在 80 和 400 中选一档，记录本人的选择理由 |
| 重复方式 | 同一份数据的三次分层留出，种子为 17、29、43 |
| 结果 | 按同一设置同一种子配对，四档共 12 行，另有 24 行明细。各档报告三轮均值和样本标准差 |
| 研究证据 | 两条研究路线、六行证据表、至少一处表面分歧、一次模拟实验、一组可追溯的数字和一条限制 |

正式数据的预测、运行、判断与引文核验由本人完成。公开仓库保留流程图、辅助工具和写作框架。原件、填写后的 Notebook、学号与提交包均留在本地 `references/local/`。

## 三人分工

| 成员 | 负责内容 | 交付与衔接 |
| --- | --- | --- |
| [2919692157lpq-boop](https://github.com/2919692157lpq-boop)（组长） | 负责实验、分析、绘图与论文写作，核对第 1 篇并对照原文确认其余引文的取舍 | 每周汇总 checkpoint 和贡献记录，给 PPT 负责人提供图、图注和结论，统稿并主讲答辩 |
| [lyc64005](https://github.com/lyc64005) | [制作并试放答辩 PPT #2](https://github.com/2919692157lpq-boop/high-dimensional-data-analysis/issues/2) | 按[六页制作说明](slides/README.md)修改组内底稿，检查第 4 页两个实线圈。组内交回可编辑 PPTX、同版 PDF、改动页码及试放时长 |
| [luojing-lj](https://github.com/luojing-lj) | 核验小论文引用的第 2 至 6 篇文献 | 按[核验任务 #1](https://github.com/2919692157lpq-boop/high-dimensional-data-analysis/issues/1)逐篇对照原文与证据表，交回页码或图号、依据及修改意见 |

上表是任务安排。[个人贡献](CONTRIBUTIONS.md)按实际完成的工作和证据登记，包括线下反馈和 PPT 修改。

## 检查与交付

- 第 7 天提交题号、个人预测、理由和第一对结果。
- 第 14 天增加自选档、图、证据表草稿及仍未解释的问题。
- 第 21 天准备题号和学号命名的 ZIP 及 90 秒说明。论文、配套 slides、每周 checkpoint 与个人贡献均需保持版本一致。最后一周按教师通知答辩。

## 启动周预实验归档

早期的 200 份试卷、最多 5,000 列、保留 10 列、20 轮五折验证与独立新试卷复测采用另一套方案。**旧稿中的 75% 不能写成课程实验结果。** 旧文件可用于理解机制和记录准备过程。

[预实验论文](paper/draft.md) · [原 Word 初稿](paper/A06-review-draft.docx) · [启动周记录](checkpoints/01-kickoff.md) · [旧版周报](checkpoints/A06-checkpoint-01.docx) · [八篇文献](references/README.md) · [模拟导读](experiments/walkthrough.md) · [原始代码](experiments/README.md)
