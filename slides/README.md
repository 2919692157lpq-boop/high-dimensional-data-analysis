# A06 汇报 PPT 制作与试放

[lyc64005](https://github.com/lyc64005) 负责[制作任务 #2](https://github.com/2919692157lpq-boop/high-dimensional-data-analysis/issues/2)，组长负责统稿与主讲。请在组长转发的 `A06-PPT-lyc64005.zip` 中打开 `README.md`，另存 `A06-defense.pptx` 后编辑。包里的 PDF 供对照原始版式，`rehearse.html` 用来练习计时。试放时请使用自己修改后的 PPT。

## 六页怎样讲完 90 秒

| 页 | 建议时间 | 内容与检查 |
| --- | --- | --- |
| 1 | 0–7 秒 | 用“随机标签也能考高分？”引出课题。核对题号、课程、班级和组员署名。 |
| 2 | 7–15 秒 | 说明模拟数据、50% 随机基线和事前预测。两条路线每轮共用训练、测试划分，均保留 12 列。 |
| 3 | 15–35 秒 | [第 1、4 篇文献](../course/reading.md)分别讨论选特征和调参数。文献图表使用错误率，引用按[核验任务 #1](https://github.com/2919692157lpq-boop/high-dimensional-data-analysis/issues/1)反馈和组长定稿同步。 |
| 4 | 35–53 秒 | 讲清[流程图](../course/paths.png)。虚线圈标出两组共同的分层。划分后，A 首次用测试标签在筛选处，B 在评分处，分别用实线圈标记。 |
| 5 | 53–70 秒 | 从新增的 80 列看分差在哪一段扩大。保留三轮散点、均值、样本标准差和 50% 基线。准确率用 %，A−B 分差用百分点。 |
| 6 | 70–90 秒 | 查同一种子的两行配对记录，按每轮测试 80 份还原两组答对份数。解释反例和结论的适用范围。 |

## 如何改稿和交回

1. 第 3、5、6 页使用可编辑表格，第 5 页图表可在 PowerPoint 内编辑数据。调整版式时保留图例和单位。
2. 用包内 `table.generated.md` 复核四档汇总，用 `output/results.csv` 和 `output/detail.csv` 追溯单轮成绩和筛选人数。沿用正式四档实验，避开启动周预实验。
3. 按[试讲安排](../defense/README.md)全屏试放，检查字号、图表遮挡和翻页，导出同版 PDF。组内交回 PPTX、PDF、改动页码、试放时长和待确认项。
4. 可以在[任务 #2](https://github.com/2919692157lpq-boop/high-dimensional-data-analysis/issues/2)记录进度。完整文件通过组内渠道交接，公开仓库不存放含姓名、学号或正式实验成绩的版本。
