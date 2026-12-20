"""将 Notebook 结果并入论文副本，并按明确的文件名单检查本地提交包。"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import zipfile

from a06_tools import check, report, require
from prepare import DATA_SHA, PRIVATE

WORK = PRIVATE / "A06"


def compose(work):
    meta, _, extra = check(work)
    require(extra is not None, "请先在 80 和 400 中选择一档并重新运行。")
    table = report(work)
    paper = (work/"paper.qmd").read_text("utf-8-sig")
    fig = ("![图 2　横轴为候选特征数 p（列，各档等距），纵轴为测试准确率（%）。"
           "A 用全表筛选，B 仅用训练集筛选。空心点为三次划分的单轮分数，"
           "实线与虚线连接各组均值，水平虚线为 50% 基线。](output/compare.png)")
    env = "、".join(f"{label} {meta[key]}" for key,label in
                 [("python","Python"),("numpy","NumPy"),("scipy","SciPy"),("pandas","pandas"),
                  ("sklearn","scikit-learn"),("matplotlib","Matplotlib")])
    paper = paper.replace("【插入结果表】",table).replace("【插入比较图】",fig)
    paper = paper.replace("【填写本次运行环境】","本次使用 "+env+"。")
    (work/"paper.generated.qmd").write_text(paper, encoding="utf-8")
    return paper


def inspect_work(work):
    check(work,final=True)
    nb = json.loads((work/"lab.ipynb").read_text("utf-8-sig"))
    codes = [c for c in nb["cells"] if c["cell_type"]=="code"
             and any(t.strip() and not t.strip().startswith("#") for t in "".join(c["source"]).splitlines())]
    require(codes and all(c.get("execution_count") is not None for c in codes),
            "请从头运行并保存 Notebook。")
    outputs = [o for c in codes for o in c["outputs"]]
    require(outputs and not any(o.get("output_type")=="error" for o in outputs),
            "请检查 Notebook 错误或缺失的运行输出。")
    with (work/"evidence.csv").open(encoding="utf-8-sig",newline="") as f:
        rows = list(csv.reader(f))
    require(len(rows)>=7 and all(len(row)==6 and all(s.strip() for s in row) for row in rows[1:]),
            "请逐篇确认六行证据表，补齐最后一栏。")
    require(hashlib.sha256((work/"data.npz").read_bytes()).hexdigest()==DATA_SHA,
            "数据与课程给出的原文件不同。请使用工作副本中的原始课程数据。")


def package(work, student_id):
    require(re.fullmatch(r"[A-Za-z0-9_-]+",student_id),"请使用本人学号")
    inspect_work(work)
    from pypdf import PdfReader
    pdf = PdfReader(work/"paper.pdf")
    text = "".join(p.extract_text() for p in pdf.pages)
    require(len(pdf.pages)>0 and "模拟" in text and "【" not in text,
            "请检查 PDF 的模拟说明、未完成标记和可读性。")
    names = ["paper.pdf","lab.ipynb","data.npz","evidence.csv","a06_tools.py",
             "draw_paths.py","paths.png","requirements.txt"]
    names += ["output/"+f for f in ("results.csv","summary.csv","detail.csv","protocol.json","compare.png")]
    target = work.parent / ("A06_"+student_id+".zip")
    for name in names:
        require((work/name).resolve().is_relative_to(work.resolve()) and (work/name).is_file(),name)
    with zipfile.ZipFile(target, "x", compression=zipfile.ZIP_DEFLATED) as z:
        for name in names:
            z.write(work/name, name)
    with zipfile.ZipFile(target) as z:
        require(z.testzip() is None and set(z.namelist())==set(names),"压缩包内容不完整")
    return target


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--compose",action="store_true",help="把结果合并到 paper.generated.qmd，不改手写稿")
    p.add_argument("--preview",action="store_true",help="用本项目的简易排版生成 PDF 校样，仅支持本模板")
    p.add_argument("--zip",metavar="STUDENT_ID",help="核对并打包指定学号的本地 ZIP，不上传")
    args = p.parse_args()
    try:
        if args.zip:
            print("请逐项复核新增文件、学号、引文、贡献和 AI 使用说明。",package(WORK,args.zip))
        elif args.compose or args.preview:
            content = compose(WORK)
            print("已生成 paper.generated.qmd，保留原稿。")
            if args.preview:
                from preview import render
                render(WORK,content)
                print("已生成 paper-preview.pdf，人工查看通过后将定稿另存为 paper.pdf。")
        else:
            inspect_work(WORK)
            print("基础核验通过。请继续人工复核引文、数字、图表、个人观察及 PDF。")
    except (ValueError,OSError,KeyError) as e:
        raise SystemExit("尚未就绪。"+str(e)) from None


if __name__=="__main__":
    main()
