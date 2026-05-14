import os
import pandas as pd

def evaluate_mr3_iou(csv_folder, output_csv="mr3_result.csv"):

    thresholds = [0.5, 0.7, 0.9]
    results = []

    for file in sorted(os.listdir(csv_folder)):

        if not file.endswith(".csv"):
            continue

        file_path = os.path.join(csv_folder, file)
        df = pd.read_csv(file_path)

        name = os.path.splitext(file)[0]

        # Total = number of rows (excluding header already handled by pandas)
        total = len(df)

        row_result = [name, total]

        # compute MR3 metrics
        for t in thresholds:

            success = (df["iou"] >= t).sum()
            rate = (success / total) * 100 if total > 0 else 0

            row_result.append(success)
            row_result.append(round(rate, 2))

        results.append(row_result)

    # -------------------------
    # output table
    # -------------------------
    columns = [
        "Method",
        "Total",
        "Success@0.5", "Rate@0.5 (%)",
        "Success@0.7", "Rate@0.7 (%)",
        "Success@0.9", "Rate@0.9 (%)"
    ]

    result_df = pd.DataFrame(results, columns=columns)

    result_df.to_csv(output_csv, index=False)

    print(f"Saved MR3 results to {output_csv}")


if __name__ == "__main__":
    evaluate_mr3_iou("iou")