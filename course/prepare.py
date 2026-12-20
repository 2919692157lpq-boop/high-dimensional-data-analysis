"""用本机题包建立一份工作副本。不会联网或修改源档案。"""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import argparse
import json
import shutil

HERE = Path(__file__).resolve().parent
PRIVATE = HERE.parent / "references" / "local"
NOTEBOOK_SHA = "f8b91f4a887ba3e6550ae2e96401ad032809ad23d60eab6f6afd0c159d0d4560"
DATA_SHA = "f699f571d1a058b551183a58fda85cd0f11d3ad58d7e061cf98b1fc9d065659c"


def edit_note(blob):
    if sha256(blob).hexdigest() != NOTEBOOK_SHA:
        raise ValueError("Notebook 版本有变化。请先核查单元位置，不按旧索引改写。")
    note = json.loads(blob)
    c = note["cells"]

    def put(i, text):
        c[i]["source"] = text.strip().splitlines(True)

    def get(i):
        return "".join(c[i]["source"])

    put(0, get(0)+"\n\n**小组工作副本**　原始题包单独保存。本页使用课程的分层留出数据。"
        "第 7 天记录在第 3 节后生成，完整结果在第 7 节导出。请亲自填写个人判断，保存运行输出。")
    put(1, get(1).replace("extra = None", 'extra = None\nextra_reason = ""  # 第二次运行时填入自己的选择理由')
        +'\nfrom a06_tools import first_pair, draw_compare, report\n'
        +'if not prediction.strip() or not why.strip():\n'
        +'    print("请先记录本人的判断和理由，再运行第 3 节。不要把看过结果后的解释填成事前预测。")')
    put(7, get(7)+'\nprint("B 的明细", details[-1])\nfirst_pair(prediction, why, a0, b0)')
    put(10, 'fig = draw_compare(res, out / "compare.png")\nplt.show()\nplt.close(fig)')
    put(13, get(13)+'\n\n![分层划分后的两条路线](paths.png)\n\n'
        '对照第 2 节逐行核验虚线圈与两个实线圈，记录自己的判断。'
        '下方先列出筛选范围和测试答对份数，原有个人核验单元留在其后。')
    src = '''trace = res.copy()
for k in ["A", "B"]:
    trace[k+"_correct"] = (trace[k]*80).round().astype(int)
trace["gap_pp"] = ((trace.A-trace.B)*100).round(4)
trace["A_vs_50_pp"] = ((trace.A-0.5)*100).round(4)
trace["B_vs_50_pp"] = ((trace.B-0.5)*100).round(4)
display(trace)
display(detail.loc[(detail.value==20) & (detail.seed==17)])'''
    put(16, 'open_question = ""  # 第 14 天，用自己的话记录一个尚未解释的问题\n'
        +get(16).replace("(out/'protocol.json')", "meta.update(extra_reason=extra_reason, open_question=open_question)\n(out/'protocol.json')")
        .replace("out.resolve()", "out")
        +'\n_ = report()\n')
    c.insert(14,{"cell_type":"code","metadata":{},"id":"paired-audit","execution_count":None,
                 "outputs":[],"source":src.splitlines(True)})
    return json.dumps(note, ensure_ascii=False, indent=1)+"\n"


def prepare(source, dst):
    if dst.exists():
        raise FileExistsError(f"{dst} 已存在，保留现有内容。需要新副本请指定 --name。")
    data = (source/"data.npz").read_bytes()
    if sha256(data).hexdigest() != DATA_SHA:
        raise ValueError("原始数据版本不同，停止生成。")
    nb = edit_note((source/"lab.ipynb").read_bytes())
    hdr = (source/"paper.qmd").read_text("utf-8-sig").split("\n---\n",1)[0]
    hdr = hdr.replace("姓名、学号、班级","【姓名、学号、班级】")
    body = (HERE/"paper-body.md").read_text("utf-8")
    dst.mkdir(parents=True)
    (dst/"lab.ipynb").write_text(nb,encoding="utf-8")
    (dst/"paper.qmd").write_text(hdr+"\n---\n\n"+body,encoding="utf-8")
    for name in ("a06_tools.py","paths.png","reading.md","draw_paths.py"):
        shutil.copyfile(HERE/name,dst/name)
    for name in ("task.qmd","requirements.txt","data.npz"):
        shutil.copyfile(source/name,dst/name)
    draft = (HERE/"evidence-draft.csv").read_text("utf-8-sig")
    if draft.splitlines()[0] != (source/"evidence.csv").read_text("utf-8-sig").splitlines()[0]:
        raise ValueError("证据表字段不一致")
    (dst/"evidence.csv").write_text(draft,encoding="utf-8-sig")
    print("已建立工作副本。",dst)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", type=Path, nargs="?", help="老师的 A06 原压缩包，已有原件时可省略")
    parser.add_argument("--name",default="A06")
    opt=parser.parse_args()
    if not opt.name.isascii() or not opt.name.replace("-","").replace("_","").isalnum():
        raise ValueError("请用英文字母、数字、短横线或下划线命名")
    source=PRIVATE/"teacher"/"A06"
    if opt.archive:
        source.mkdir(parents=True,exist_ok=True)
        with ZipFile(opt.archive) as z:
            for name in ("lab.ipynb","task.qmd","task.pdf","paper.qmd","paper.pdf","data.npz",
                         "requirements.txt","run_lab.py","preview.csv","evidence.csv","make_data.py",
                         "task.html","paper.html"):
                item=z.getinfo("A06/"+name)
                if item.file_size>5_000_000:
                    raise ValueError("题包内文件过大，请先核对版本")
                target=source/name
                original=z.read(item)
                if target.exists():
                    if target.read_bytes()!=original:
                        raise FileExistsError(f"{name} 已有不同版本，未覆盖")
                else:
                    target.write_bytes(original)
    prepare(source, PRIVATE/opt.name)


if __name__=="__main__":
    main()
