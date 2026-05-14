import os
import csv

def get_single_line_files(labels_dir):
    """
    返回所有「只有一行數據」的 txt 文件名（包含 .txt）
    """
    file_set = set()

    for file in os.listdir(labels_dir):
        if not file.endswith(".txt"):
            continue

        file_path = os.path.join(labels_dir, file)

        with open(file_path, "r") as f:
            lines = [l.strip() for l in f.readlines() if l.strip()]

        if len(lines) == 1:
            file_set.add(file)  # ✅ 直接用完整文件名

    return file_set



def merge_baseline_transformed(baseline_dir, transformed_dir, file_set, save_path):
    """
    這是保存的txt
    合併 baseline 和 transformed 的單行標註

    輸出：
        filename + baseline數據 + transformed數據
    """

    with open(save_path, "w") as out_f:

        for file in os.listdir(transformed_dir): #帶後綴
            print("each filename in transformed dir: ",file)
            if not file.endswith(".txt"):
                continue

            # ✅ 只保留 baseline 中存在的
            if file not in file_set:
                continue

            base_path = os.path.join(baseline_dir, file)
            trans_path = os.path.join(transformed_dir, file)
            print("File name: ", file)


            # ===== 讀 baseline 去掉首尾特殊符號=====
            with open(base_path, "r") as f:
                base_line = f.readline().strip() 
                print("base_line: ", base_line)
            # ===== 讀 transformed =====
            with open(trans_path, "r") as f:
                trans_line = f.readline().strip()
                print("trans_line: ", trans_line)

            # ⚠️ 防止空行
            if not base_line or not trans_line:
                continue

            name = file[:-4]

            out_f.write(f"{name} {base_line} {trans_line}\n")


def merge_baseline_transforms_txt(baseline_dir, transformed_dirs, file_set, save_dir):
    """
    這是保存的txt
    baseline vs 多個 transformed_dir 批量對齊合併

    輸出：
        每個 transformed_dir → 一個 txt
        文件名 = folder_name.txt
    """

    os.makedirs(save_dir, exist_ok=True)

    for transformed_dir in transformed_dirs:

        folder_name = os.path.basename(transformed_dir.rstrip("/")) #取純文件夾名字
        save_path = os.path.join(save_dir, f"{folder_name}.txt")#遭存儲的文件，及路徑帶後綴

        print("Processing:", folder_name)

        with open(save_path, "w") as out_f:

            for file in os.listdir(transformed_dir):
                if not file.endswith(".txt"):
                    continue

                if file not in file_set:
                    continue

                base_path = os.path.join(baseline_dir, file)
                trans_path = os.path.join(transformed_dir, file)

                # ===== read baseline =====
                with open(base_path, "r") as f:
                    base_line = f.readline().strip()

                # ===== read transformed =====
                with open(trans_path, "r") as f:
                    trans_line = f.readline().strip()

                if not base_line or not trans_line:
                    continue

                name = file[:-4]

                out_f.write(f"{name} {base_line} {trans_line}\n")

def merge_baseline_transforms_csv(
    baseline_dir,
    transformed_dirs,
    file_set,
    save_dir
):
    """
    保存的csv
    baseline vs 多个 transformed_dir 批量对齐合并（CSV版本）

    输出：
        每个 transformed_dir → 一个 CSV
        格式：
        filename, cls1, x1, y1, w1, h1, cls2, x2, y2, w2, h2
    """

    os.makedirs(save_dir, exist_ok=True)

    for transformed_dir in transformed_dirs:

        folder_name = os.path.basename(transformed_dir.rstrip("/"))
        save_path = os.path.join(save_dir, f"{folder_name}.csv")

        print("Processing:", folder_name)

        with open(save_path, "w", newline="") as csvfile:

            writer = csv.writer(csvfile)

            # ===== 表头（你确认的版本）=====
            writer.writerow([
                "filename",
                "cls1", "x1", "y1", "w1", "h1", 
                "cls2", "x2", "y2", "w2", "h2"
            ])

            for file in os.listdir(transformed_dir):

                if not file.endswith(".txt"):
                    continue

                if file not in file_set:
                    continue

                base_path = os.path.join(baseline_dir, file)
                trans_path = os.path.join(transformed_dir, file)

                # ===== read YOLO baseline =====
                with open(base_path, "r") as f:
                    base_line = f.readline().strip()

                # ===== read YOLO transformed =====
                with open(trans_path, "r") as f:
                    trans_line = f.readline().strip()

                if not base_line or not trans_line:
                    continue

                base = base_line.split()
                trans = trans_line.split()

                # ===== 防呆 =====
                if len(base) < 6 or len(trans) < 6:
                    continue

                name = file[:-4]

                writer.writerow([
                    name,

                    base[0], base[1], base[2], base[3], base[4], 
                    trans[0], trans[1], trans[2], trans[3], trans[4]
                ])
                


if __name__ == "__main__":
    #單個的操作：merge_baseline_transformed
    # baseline_dir ="baseline"
    # file_set= get_single_line_files(baseline_dir)
    # print(len(file_set))

    # transformed_dir = "t1"
    # save_path="t1.txt"
    # merge_baseline_transformed(baseline_dir, transformed_dir, file_set, save_path)

    #多個操作: 這3個數據需要調整
    baseline_dir="baseline"     #baseline 的預測結果文件夾，裏面很多txt文件
    
    transformed_dirs=["rain0.2","rain0.4","rain0.65"] #transformed 的預測結果文件夾們
    save_dir="dataset"  #保存的結果文件夾

    #下面的不需要改變
    #1.先獲取幾個
    file_set= get_single_line_files(baseline_dir)
    print("Total files with only one object for baseline preditions: ", len(file_set))
    
    #2.再批量處理
    merge_baseline_transforms_csv(baseline_dir, transformed_dirs, file_set, save_dir)