import pandas as pd

def yolo_to_xyxy(x, y, w, h):
    """
    YOLO -> xyxy
    """
    x1 = x - w / 2
    y1 = y - h / 2
    x2 = x + w / 2
    y2 = y + h / 2
    return x1, y1, x2, y2


def iou(box1, box2):
    """
    box: [x1,y1,x2,y2]
    """
    xa = max(box1[0], box2[0])
    ya = max(box1[1], box2[1])
    xb = min(box1[2], box2[2])
    yb = min(box1[3], box2[3])

    inter = max(0, xb - xa) * max(0, yb - ya)

    area1 = (box1[2] - box1[0]) * (box1[3] - box1[1])
    area2 = (box2[2] - box2[0]) * (box2[3] - box2[1])

    union = area1 + area2 - inter

    return inter / union if union > 0 else 0


def compute_iou_from_csv(input_csv, output_csv):
    """   
    只计算和保存class一致的IoU, 保存到iou_for_class_correct
    1. cls1 == cls2 才计算 IoU
    2. 输出新 CSV
    """

    df = pd.read_csv(input_csv)
    results = []

    for _, row in df.iterrows():

        # ===== cls filter =====
        cls_match = int(row["cls1"] == row["cls2"])

        if cls_match == 0:
            continue

        # ===== bbox1 =====
        b1 = yolo_to_xyxy(
            row["x1"], row["y1"], row["w1"], row["h1"]
        )

        # ===== bbox2 =====
        b2 = yolo_to_xyxy(
            row["x2"], row["y2"], row["w2"], row["h2"]
        )

        iou_val = iou(b1, b2)

        results.append([
            row["filename"],
            row["cls1"],
            row["cls2"],
            iou_val
        ])

    # ===== save =====
    out_df = pd.DataFrame(results, columns=[
        "filename", "cls1", "cls2", "iou"
    ])

    out_df.to_csv(output_csv, index=False)



def compute_all_iou(input_output_pairs):
    """
    无论class正确与否, 全部计算IoU, 放到iou_total中
    Args:
        input_output_pairs: list of tuples
            [(input_csv, output_csv), (input_csv2, output_csv2), ...]

    Each CSV must contain:
        x1, y1, w1, h1, x2, y2, w2, h2
        (cls columns optional, not used here)
    """

    for input_csv, output_csv in input_output_pairs:

        df = pd.read_csv(input_csv)
        results = []

        for _, row in df.iterrows():

            # ===== baseline bbox =====
            b1 = yolo_to_xyxy(
                row["x1"], row["y1"], row["w1"], row["h1"]
            )

            # ===== transformed bbox =====
            b2 = yolo_to_xyxy(
                row["x2"], row["y2"], row["w2"], row["h2"]
            )

            # ===== IoU =====
            iou_val = iou(b1, b2)

            results.append([
                row["filename"],
                row["cls1"],
                row["cls2"],
                iou_val
            ])

        # ===== save =====
        out_df = pd.DataFrame(results, columns=[
            "filename", "cls1", "cls2", "iou"
        ])

        out_df.to_csv(output_csv, index=False)

        print(f"[DONE] {input_csv} -> {output_csv}")

if __name__ == "__main__":

    # input_csv="dataset/sp0.7.csv" #需要定義， 分析哪个csv
    # output_csv="iou/sp0.7.csv"    #需要定義, iou结果保存的地方
    # compute_iou_from_csv(input_csv, output_csv)

    input_output_pairs=[
        ("dataset/sp0.7.csv","iou/sp0.7.csv"),
        ("dataset/sp0.5.csv","iou/sp0.5.csv"),
        ("dataset/sp0.2.csv","iou/sp0.2.csv"),
        ("dataset/dag0.1.csv","iou/dag0.1.csv"),
        ("dataset/dag0.14.csv","iou/dag0.14.csv"),
        ("dataset/dag0.06.csv","iou/dag0.06.csv"),
        ("dataset/fog0.2.csv","iou/fog0.2.csv"),
        ("dataset/fog0.5.csv","iou/fog0.5.csv"),
        ("dataset/fog0.7.csv","iou/fog0.7.csv"),
        ("dataset/gaussian15.csv","iou/gaussian15.csv"),
        ("dataset/gaussian25.csv","iou/gaussian25.csv"),
        ("dataset/gaussian35.csv","iou/gaussian35.csv"),
        ("dataset/rain0.2.csv","iou/rain0.2.csv"),
        ("dataset/rain0.4.csv","iou/rain0.4.csv"),
        ("dataset/rain0.65.csv","iou/rain0.65.csv")
    ]
    compute_all_iou(input_output_pairs)