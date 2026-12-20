# A06　课程实验工作说明

[两页核对单](A06-guide.pdf) · [流程图](paths.png) · [论文框架](paper-body.md) · [文献定位](reading.md) · [证据表草稿](evidence-draft.csv)

本目录适配老师发放的 A06 单题包。仓库保留原有的启动周预实验以便回看。正式实验以本地课程工作副本为准。这里的代码只辅助记录、制图和查错，模型与分层划分使用题包原来的实现。

## 组长从这里开始

Windows 电脑上已备好工作副本时，双击 [open_lab.cmd](open_lab.cmd)。启动器只监听本机，直接进入 `references/local/A06/lab.ipynb`。终端窗口需在实验期间保持打开。下列文件都相对于这个工作目录。

1. **先写预测。** 在第一个代码格填 `prediction` 和 `why`。保留 `extra = None`，按顺序运行到第 3 节，停下核对 p = 20、种子 17 的第一对结果。检查 `day07.generated.md`，需要改写时请另存为自己的周报。
2. **先跑默认三档，再加一档。** 完成默认版后，若要保留该版，另存 Notebook 和输出。把 `extra` 改为 80 或 400，在 `extra_reason` 中写自己的理由，重启内核重新运行。预期有 12 行主表和 24 行明细。第 6 节保留本人独立核验的位置。
3. **写下自己的判断。** 第 7 节填 `observation`、`limit_of_claim`、`open_question`，至少追溯一组原始数值。重启内核，全部运行，保存带输出的 Notebook。检查 `output/` 五件产物和 `day14.generated.md`。后缀为 `.generated` 的材料随重跑刷新。
4. **查文献和写作。** [证据表草稿](evidence-draft.csv)的末栏由本人逐篇填写。请记录实际检索和纳入过程，核验一篇自找论文。修改工作副本中的 `paper.qmd`，保留自动插入图、表和版本信息的三个标记。其他【】由本人完成并去掉。第 6 节的观察和正文保持一致。
5. **导出。** 在项目根目录运行下面的命令。自动工具读取已有结果，对手写源稿不做改动。校样器支持当前模板的标题、段落、链接、图和结果表。若新增公式或复杂排版，改用 Quarto 对合并稿渲染。

```powershell
.\.venv\Scripts\python.exe course/finish.py --preview
```

输出在工作目录内，含合并稿 `paper.generated.qmd` 和校样 `paper-preview.pdf`。确认内容、图号、个人信息、工具说明和引文后，把最终版另存为 `paper.pdf`。检查时请对照[分阶段清单](../checkpoints/course.md)。论文正文建议 2,000–3,500 个汉字，综述上限按题包的 4,000 字执行。

## 打包前

```powershell
.\.venv\Scripts\python.exe course/finish.py
.\.venv\Scripts\python.exe course/finish.py --zip 本人学号
```

第二条用实际学号替换“本人学号”。程序核对基本字段、数据版本、Notebook 输出和文件清单，写入 `references/local/A06_学号.zip`，不上传，也不覆盖已有同名文件。默认收录论文 PDF、Notebook、数据、两张图所需的文件、实验依赖、证据表和五个输出文件。**若另写程序或增加输出，请补充打包清单。** 课程 slides、每周报告及个人贡献另按老师通知交付。组内成员是否分别交包，以通知为准。

## 其他成员在自己的电脑上准备

需要持有老师发的同一版本题包。只取一份本地副本，准备脚本不执行题包中的代码。若只负责 PPT 或复核圈注，直接参考上方流程图即可。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe course/prepare.py "本人电脑上的题包路径.zip"
.\.venv\Scripts\python.exe -m pip install -r references/local/A06/requirements.txt pypdf reportlab
.\course\open_lab.cmd
```

本机复核用 Python 3.13.14、NumPy 2.5.5、pandas 2.3.3、SciPy 1.18.1、scikit-learn 1.8.0、Matplotlib 3.11.2、JupyterLab 4.7.0。校样功能使用 Windows 等线字体。其他系统可用 `python -m jupyterlab` 打开工作副本，并用 `--compose` 生成合并稿后另行渲染。

## 版本与边界

- `references/local/teacher/A06/` 保存原件，`references/local/A06/` 是学生工作副本。二者及本地实验环境均受 Git 忽略规则保护。个人信息、运行日志与提交包不要放在公开目录。
- 工作副本保留原始的加载、分层、筛选、拟合与评分代码，增补首对结果、同轮对照、输出检查和作图。图中 A 用青绿色圆点，B 用橙色方点。
- 运行前的预测、本人运行记录、判断、阅读核验与工具使用说明都要如实保留。测试脚本的演示数据不属于课程结果。
