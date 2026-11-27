"""Generate self-contained SVG charts from official results and timing CSV."""
from __future__ import annotations
import csv
import html
import json
from pathlib import Path
from experiments.run_official import ROOT, OUTPUT
from experiments.select_thresholds import METHODS

FIGURES=ROOT/"results"/"figures"
LABELS={"AST":"AST gốc","Full":"Full","No_R1":"Bỏ R1","No_R2":"Bỏ R2","No_R3":"Bỏ R3"}
COLORS={"precision":"#355c91","recall":"#16817a","f1":"#423c78","fpr":"#b56a35"}


def text(x,y,s,size=14,color="#223047",anchor="start",weight="normal"):
    return f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{html.escape(str(s))}</text>'


def rect(x,y,w,h,fill,rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'


def svg(path,w,h,body):
    FIGURES.mkdir(parents=True,exist_ok=True)
    path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'+rect(0,0,w,h,"#ffffff")+"".join(body)+"</svg>\n",encoding="utf-8")


def metric_chart(d):
    w,h=1000,650
    b=[text(32,40,"Kết quả trên tập test độc lập",26,weight="bold"),
       text(32,65,f"Tập chung: {d['common_pairs']} cặp • ngưỡng đã khóa tại M4 • phần trăm",14,"#536277")]
    for i,(k,label) in enumerate((("precision","Precision"),("recall","Recall"),("f1","F1"),("fpr","FPR"))):
        x=32+205*i
        b += [rect(x,84,13,13,COLORS[k],2),text(x+20,96,label,13)]
    x0=145; scale=775
    for tick in range(0,101,20):
        x=x0+scale*tick/100
        b += [f'<line x1="{x}" y1="112" x2="{x}" y2="590" stroke="#e1e7ee"/>',text(x,610,tick,12,"#536277","middle")]
    for i,m in enumerate(METHODS):
        y=120+i*52
        b += [text(32,y+22,LABELS.get(m,m),15,weight="bold" if m=="Full" else "normal")]
        for j,k in enumerate(COLORS):
            v=d["metrics"][m]["common_cohort"][k]
            yy=y+j*11
            if v is None:
                b.append(text(x0+3,yy+9,"NA",10))
                continue
            width=scale*v
            b += [rect(x0,yy,width,8,COLORS[k],2),text(min(x0+width+4,960),yy+8,f"{v*100:.1f}",10,COLORS[k])]
    b.append(text(32,638,"Nguồn: results/official_results.json, metrics.common_cohort. FPR càng thấp càng tốt.",12,"#536277"))
    svg(FIGURES/"test_metrics.svg",w,h,b)


def recall_chart(d):
    w,h=950,535
    b=[text(30,40,"Recall theo nhóm biến đổi",26,weight="bold"),
       text(30,65,"Cặp tổ hợp có thể thuộc nhiều nhóm; số mẫu ghi theo từng ô.",14,"#536277")]
    for j,r in enumerate(("R1","R2","R3")):
        b.append(text(330+j*230,105,r,17,anchor="middle",weight="bold"))
    for i,m in enumerate(METHODS):
        y=120+i*41
        b.append(text(30,y+23,LABELS.get(m,m),15,weight="bold" if m=="Full" else "normal"))
        for j,r in enumerate(("R1","R2","R3")):
            g=d["metrics"][m]["common_cohort"]["recall_by_rule"][r]
            x=220+j*230
            v=g["recall"]
            b.append(rect(x,y,220,34,"#e7edf2",4))
            if v is not None:
                b.append(rect(x,y,220*v,34,"#b7dcd4",4))
            b.append(text(x+110,y+22,"NA" if v is None else f"{v*100:.1f}% ({g['tp']}/{g['eligible']})",14,anchor="middle"))
    b.append(text(30,516,"Nguồn: results/ablation.csv (common_cohort).",12,"#536277"))
    svg(FIGURES/"rule_recall.svg",w,h,b)


def timing_chart():
    rows=list(csv.DictReader((ROOT/"results/timing_summary.csv").open(encoding="utf-8",newline="")))
    rows=[r for r in rows if r["stratum"]!="all"]
    w,h=920,500
    b=[text(30,40,"Thời gian xử lý không cache theo kích thước cây",24,weight="bold"),
       text(30,65,"Trung vị tổng thời gian (ms) • 3 cặp/nhóm × 3 lần đo/phương án",14,"#536277"),
       rect(30,85,14,14,"#355c91"),text(52,97,"AST gốc",13),rect(150,85,14,14,"#16817a"),text(172,97,"Full",13)]
    maxv=max(float(r["total_ms_median"]) for r in rows)*1.12
    for i,r in enumerate(rows):
        y=130+i*49
        v=float(r["total_ms_median"]); x=240
        b += [text(30,y+18,f"{r['stratum']} / {r['method']}",15),
              text(30,y+33,f"{r['min_raw_nodes']}–{r['max_raw_nodes']} nút",11,"#536277"),
              rect(x,y,610*v/maxv,28,"#355c91" if r["method"]=="AST" else "#16817a",3),
              text(x+610*v/maxv+7,y+18,f"{v:.2f}",13)]
    b.append(text(30,470,"Nguồn: results/timing_summary.csv. Không so trực tiếp với thời gian batch JPlag.",12,"#536277"))
    svg(FIGURES/"timing_by_size.svg",w,h,b)


if __name__=="__main__":
    d=json.loads(OUTPUT.read_text(encoding="utf-8"))
    metric_chart(d)
    recall_chart(d)
    timing_chart()
    print("Generated 3 SVG charts from official artifacts")
