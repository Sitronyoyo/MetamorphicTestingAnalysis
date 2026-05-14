import pandas as pd
import matplotlib.pyplot as plt
import numpy as np



#mr1 satisfied rate 折线图
def plot_satisfied_rate_vs_level_MR1():
    """
    MR1: satisfied_rate_vs_level 折线图
    """

    # Levels
    levels = ["L1", "L2", "L3"]

    # Satisfied rate data (%)
    data = {
        "Fog": [99.73, 99.19, 97.56],
        "Rain": [95.93, 69.11, 45.26],
        "Gaussian": [81.95, 18.97, 4.34],
        "Salt-and-Pepper": [6.50, 3.12, 1.76],
        "DAG (Adversarial)": [99.73, 99.46, 97.56],
    }

    plt.figure(figsize=(8, 5))

    for name, values in data.items():
        plt.plot(levels, values, marker='o', linewidth=2, label=name)

    plt.xticks(levels)
    plt.xlabel("Perturbation Level")
    plt.ylabel("Satisfied Rate (%)")
    plt.title("MR1: Satisfied Rate Across Perturbation Types and Levels")

    plt.ylim(bottom=0, top=100)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()

    plt.tight_layout()
    plt.savefig("mr1_satisfied_rate_vs_level.png", dpi=300, bbox_inches="tight")
    plt.close()

#mr1 折线图 violation rate
def plot_violation_rate_vs_level_MR1():
    """
    MR1: violation_rate_vs_level 折线图
    """

    # Levels
    levels = ["L1", "L2", "L3"]

    # Violation rate data (%)
    data = {
        "Fog": [0.27, 0.81, 2.44],
        "Rain": [4.07, 30.89, 54.74],
        "Gaussian": [18.05, 81.03, 95.66],
        "Salt-and-Pepper": [93.50, 96.88, 98.24],
        "DAG (Adversarial)": [0.27, 0.54, 2.44],
    }

    plt.figure(figsize=(8, 5))

    for name, values in data.items():
        plt.plot(levels, values, marker='o', linewidth=2, label=name)

    plt.xticks(levels)
    plt.xlabel("Perturbation Level")
    plt.ylabel("Violation Rate (%)")
    plt.title("MR1: Violation Rate Across Perturbation Types and Levels")

    plt.ylim(bottom=-1, top=100)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()

    plt.tight_layout()
    plt.savefig("mr1_violation_rate_vs_level.png", dpi=300, bbox_inches="tight")
    plt.close()

# MR1 bar 也是关于success 的
def plot_relative_ranking_mean_mr1():
    """
    每种噪音的Violation rate 的平均值， 做成一个bar
    """
    
    data_dict = {
        "Fog":              [0.27, 0.81, 2.44],
        "Rain":             [4.07, 30.89, 54.74],
        "Gaussian Noise":   [18.05, 81.03, 95.66],
        "Salt-and-Pepper": [93.5, 96.88, 98.24],
        "DAG (Adversarial)": [0.27, 0.54, 2.44],
    }

    methods = []
    mean_scores = []

    # -------------------------
    # compute mean
    # -------------------------
    for k, v in data_dict.items():
        methods.append(k)
        mean_scores.append(sum(v) / len(v))

    # -------------------------
    # sort by mean (high → low)
    # -------------------------
    #sorted_pairs = sorted(zip(methods, mean_scores), key=lambda x: x[1], reverse=True)
    #methods, mean_scores = zip(*sorted_pairs)

    # -------------------------
    # plot
    # -------------------------
    plt.figure(figsize=(9, 5))

    bars = plt.bar(methods, mean_scores, alpha=0.75,  width=0.5)

    # line trend
    #plt.plot(methods, mean_scores, marker='o', linewidth=2, color='red')

    # -------------------------
    # add value labels (%)
    # -------------------------
    for bar, val in zip(bars, mean_scores):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            val + 1,
            f"{val:.2f}%",
            ha='center',
            va='bottom',
            fontsize=10
        )

    # -------------------------
    # styling
    # -------------------------
    plt.ylabel("Mean Violation Rate (%)")
    plt.title("MR1: Mean Violation Rate (%) Across Perturbation Types")
    plt.ylim(0, 105)
    plt.xticks(rotation=20)
    plt.grid(axis='y', linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.savefig("mr1_bar_trend.png", dpi=300, bbox_inches="tight")
    plt.close()




# MR2 success rate 折线图
def plot_success_rate_vs_level_MR2():
    """
    MR2: success_rate_vs_level 折线图
    """

    # Levels
    levels = ["L1", "L2", "L3"]

    # Success/satisfied rate data (%)
    data = {
        "Fog": [99.73, 99.59, 98.61],
        "Rain": [98.45, 86.86, 85.33],        
        "Gaussian": [93.39, 90.71, 93.75],
        "Salt-and-Pepper": [95.83, 100.00, 100.00],        
        "DAG (Adversarial)": [92.66, 90.60, 88.61],
    }

    plt.figure(figsize=(8, 5))

    for name, values in data.items():
        plt.plot(levels, values, marker='o', linewidth=2, label=name)

    plt.xticks(levels)
    plt.xlabel("Perturbation Level")
    plt.ylabel("Satisfied Rate (%)")
    plt.title("MR2: Satisfied Rate Across Perturbation Types and Levels")
    plt.ylim(80, 101)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()

    plt.tight_layout()
    plt.savefig("mr2_success_rate_vs_level.png", dpi=300, bbox_inches="tight")
    plt.close()
#MR2 折线图， voiolation rate 
def plot_violation_rate_vs_level_MR2():
    """
    MR2: violation_rate_vs_level 折线图
    """

    # Levels
    levels = ["L1", "L2", "L3"]

    # Violation rate data (%)
    data = {
        "Fog": [0.27, 0.41, 1.39],
        "Rain": [1.55, 13.14, 14.67],
        "Gaussian": [6.61, 9.29, 6.25],
        "Salt-and-Pepper": [4.17, 0.00, 0.00],
        "DAG (Adversarial)": [7.34, 9.40, 11.39],
    }

    plt.figure(figsize=(8, 5))

    for name, values in data.items():
        plt.plot(levels, values, marker='o', linewidth=2, label=name)

    plt.xticks(levels)
    plt.xlabel("Perturbation Level")
    plt.ylabel("Violation Rate (%)")
    plt.title("MR2: Violation Rate Across Perturbation Types and Levels")

    #plt.ylim(0, 20)
    plt.ylim(bottom=-1, top=20)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()

    plt.tight_layout()
    plt.savefig("mr2_violation_rate_vs_level.png", dpi=300, bbox_inches="tight")
    plt.close()


# MR2 bar 也是关于success 的
def plot_relative_ranking_mean_mr2():
    """
    每种噪音的Violation rate 的平均值， 做成一个bar
    """
    
    data_dict = {
        "Fog":              [0.27, 0.55, 1.39],
        "Rain":             [1.55, 13.14, 14.67],
        "Gaussian Noise":   [6.61, 9.29, 6.25],
        "Salt-and-Pepper": [4.17, 0.00, 0.00],
        "DAG (Adversarial)": [7.34, 9.40, 11.39],
    }

    methods = []
    mean_scores = []

    # -------------------------
    # compute mean
    # -------------------------
    for k, v in data_dict.items():
        methods.append(k)
        mean_scores.append(sum(v) / len(v))

    # -------------------------
    # sort by mean (high → low)
    # -------------------------
    #sorted_pairs = sorted(zip(methods, mean_scores), key=lambda x: x[1], reverse=True)
    #methods, mean_scores = zip(*sorted_pairs)

    # -------------------------
    # plot
    # -------------------------
    plt.figure(figsize=(9, 5))

    bars = plt.bar(methods, mean_scores, alpha=0.75,  width=0.5)

    # line trend
    #plt.plot(methods, mean_scores, marker='o', linewidth=2, color='red')

    # -------------------------
    # add value labels (%)
    # -------------------------
    for bar, val in zip(bars, mean_scores):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            val + 1,
            f"{val:.2f}%",
            ha='center',
            va='bottom',
            fontsize=10
        )

    # -------------------------
    # styling
    # -------------------------
    plt.ylabel("Mean Violation Rate (%)")
    plt.title("MR2: Mean Violation Rate (%) Across Perturbation Types")
    plt.ylim(0, 40)
    plt.xticks(rotation=20)
    plt.grid(axis='y', linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.savefig("mr2_bar_trend.png", dpi=300, bbox_inches="tight")
    plt.close()



# MR3  satisfied rate vs IoU 折线图
def plot_mr3_iou_threshold_curve():

    # -------------------------
    # IoU thresholds
    # -------------------------
    thresholds = [0.5, 0.7, 0.9]

    # -------------------------
    # MR3 data (Success rates %)
    # -------------------------
    data = {        
        "Fog": [100.00, 99.86, 97.83],     
        "Rain": [99.01, 96.33, 73.87],
        "Gaussian": [98.02, 94.88, 66.12],
        "Salt-and-Pepper": [97.92, 93.75, 58.33],
        "DAG (Adversarial)": [98.64, 95.92, 77.72],
    }

    plt.figure(figsize=(8, 5))

    # -------------------------
    # plot each perturbation
    # -------------------------
    for name, values in data.items():
        plt.plot(
            thresholds,
            values,
            marker='o',
            linewidth=2,
            label=name
        )

    # -------------------------
    # styling
    # -------------------------
    plt.xlabel("IoU Threshold")
    plt.ylabel("Satisfied Rate (%)")
    plt.title("MR3: IoU Threshold Curve")

    plt.xticks(thresholds)
    plt.ylim(50, 105)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()

    plt.tight_layout()

    # save figure
    plt.savefig("mr3_iou_threshold_curve.png", dpi=300, bbox_inches="tight")
    plt.close()


#MR3 BAR
def plot_mr3_ranking_bar():

    thresholds = np.array([0.5, 0.7, 0.9])

    data = {
        "DAG": [98.64, 95.92, 77.72],
        "Fog": [100.00, 99.86, 97.83],
        "Gaussian": [98.02, 94.88, 66.12],
        "Rain": [99.01, 96.33, 73.87],
        "Salt-Pepper": [97.92, 93.75, 58.33],
    }

    names = []
    scores = []

    for k, v in data.items():
        v = np.array(v)

        # mean
        mean_score = v.mean()

        # AUC (optional but useful)
        auc = np.trapz(v, thresholds) / (thresholds[-1] - thresholds[0])

        names.append(k)
        scores.append(mean_score)

    # sort
    sorted_pairs = sorted(zip(names, scores), key=lambda x: x[1], reverse=True)
    names, scores = zip(*sorted_pairs)

    plt.figure(figsize=(8, 5))
    bars = plt.bar(names, scores,  width=0.5)

    for bar, val in zip(bars, scores):
        plt.text(
            bar.get_x() + bar.get_width()/2,
            val + 0.8,
            f"{val:.2f}%",
            ha='center'
        )

    plt.ylabel("Mean Success Rate (%)")
    plt.title("MR3 Robustness Ranking (Mean Success Rate)")
    plt.xticks(rotation=20)
    plt.ylim(0, 105)
    plt.grid(axis='y', linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.savefig("mr3_ranking_bar.png", dpi=300, bbox_inches="tight")
    plt.close()

#MR3折线图， 一张图一个IoU, X 是level 
def plot_mr3_violation_vs_level(iou_threshold):
    """
    MR3: Violation Rate vs Level (given IoU threshold)

    Args:
        iou_threshold (float): 0.5, 0.7, or 0.9
    """

    # -------------------------
    # Levels
    # -------------------------
    levels = ["L1", "L2", "L3"]

    # -------------------------
    # Data for different IoU thresholds
    # -------------------------
    data_by_iou = {
        0.5: {
            "Fog": [0.00, 0.14, 0.28],
            "Rain": [0.99, 8.04, 12.57],
            "Gaussian": [1.98, 5.71, 6.25],
            "Salt-and-Pepper": [2.08, 0.00, 0.00],
            "DAG (Adversarial)": [1.36, 2.04, 2.34],
        },
        0.7: {
            "Fog": [0.14, 1.23, 1.94],
            "Rain": [3.67, 22.35, 35.33],
            "Gaussian": [5.12, 7.86, 12.50],
            "Salt-and-Pepper": [6.25, 4.35, 0.00],
            "DAG (Adversarial)": [4.08, 5.72, 6.87],
        },
        0.9: {
            "Fog": [2.17, 12.01, 25.56],
            "Rain": [26.13, 57.84, 78.14],
            "Gaussian": [33.88, 58.57, 62.50],
            "Salt-and-Pepper": [41.67, 52.17, 30.77],
            "DAG (Adversarial)": [22.28, 32.29, 38.60],
        }
    }

    # -------------------------
    # Check input
    # -------------------------
    if iou_threshold not in data_by_iou:
        raise ValueError("IoU must be one of: 0.5, 0.7, 0.9")

    data = data_by_iou[iou_threshold]

    plt.figure(figsize=(8, 5))

    # -------------------------
    # Plot lines
    # -------------------------
    for name, values in data.items():
        plt.plot(
            levels,
            values,
            marker='o',
            linewidth=2,
            label=name
        )

    # -------------------------
    # Styling
    # -------------------------
    plt.xlabel("Perturbation Level")
    plt.ylabel("Violation Rate (%)")
    plt.title(f"MR3: Violation Rate vs Perturbation Level (IoU = {iou_threshold})")

    plt.xticks(levels)

    # 自适应y范围（更美观）
    if iou_threshold == 0.5:
        plt.ylim(-1, 15)
    elif iou_threshold == 0.7:
        plt.ylim(-1, 40)
    else:
        plt.ylim(0, 85)

    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()

    plt.tight_layout()

    # -------------------------
    # Save figure
    # -------------------------
    plt.savefig(f"mr3_violation_vs_level_iou_{iou_threshold}.png",
                dpi=300, bbox_inches="tight")

    plt.close()




#MR3 折线图， Level 固定， 横坐标是IoU
def plot_mr3_violation_vs_iou_by_level(level_id):
    """
    MR3: Violation Rate vs IoU Threshold (fixed level)

    Args:
        level_id (int): 1, 2, or 3 corresponding to L1, L2, L3
    """

    # -------------------------
    # IoU thresholds
    # -------------------------
    ious = [0.5, 0.7, 0.9]

    level_map = {
        1: 0,
        2: 1,
        3: 2
    }

    if level_id not in level_map:
        raise ValueError("level_id must be 1, 2, or 3")

    idx = level_map[level_id]

    # -------------------------
    # Data: [L1, L2, L3] × [IoU0.5, 0.7, 0.9]
    # -------------------------
    data = {
        "Fog": [
            [0.00, 0.14, 2.17],
            [0.14, 1.23, 12.01],
            [0.28, 1.94, 25.56],
        ],
        "Rain": [
            [0.99, 3.67, 26.13],
            [8.04, 22.35, 57.84],
            [12.57, 35.33, 78.14],
        ],
        "Gaussian": [
            [1.98, 5.12, 33.88],
            [5.71, 7.86, 58.57],
            [6.25, 12.50, 62.50],
        ],
        "Salt-and-Pepper": [
            [2.08, 6.25, 41.67],
            [0.00, 4.35, 52.17],
            [0.00, 0.00, 30.77],
        ],
        "DAG (Adversarial)": [
            [1.36, 4.08, 22.28],
            [2.04, 5.72, 32.29],
            [2.34, 6.87, 38.60],
        ],
    }

    plt.figure(figsize=(8, 5))

    # -------------------------
    # plot each perturbation
    # -------------------------
    for name, values in data.items():
        values = np.array(values)
        plt.plot(
            ious,
            values[idx],
            marker='o',
            linewidth=2,
            label=name
        )

    # -------------------------
    # styling
    # -------------------------
    plt.xlabel("IoU Threshold")
    plt.ylabel("Violation Rate (%)")

    plt.title(f"MR3: Violation Rate vs IoU Threshold (L{level_id})")

    plt.xticks(ious)

    plt.ylim(-1, 80)

    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()

    plt.tight_layout()

    plt.savefig(f"mr3_violation_vs_iou_L{level_id}.png",
                dpi=300,
                bbox_inches="tight")

    plt.close()


def plot_mr3_violation_ranking_bar():

    # -------------------------
    # 固定顺序（和折线图一致）
    # -------------------------
    names = [
        "Fog",
        "Rain",
        "Gaussian",
        "Salt-and-Pepper",
        "DAG (Adversarial)"
    ]

    # -------------------------
    # MR3 violation rate data (%)
    # 每个都是 3 levels × 3 IoUs
    # -------------------------
    data = {
        "Fog": [
            0.00, 0.14, 2.17,
            0.14, 1.23, 12.01,
            0.28, 1.94, 25.56
        ],
        "Rain": [
            0.99, 3.67, 26.13,
            8.04, 22.35, 57.84,
            12.57, 35.33, 78.14
        ],
        "Gaussian": [
            1.98, 5.12, 33.88,
            5.71, 7.86, 58.57,
            6.25, 12.50, 62.50
        ],
        "Salt-and-Pepper": [
            2.08, 6.25, 41.67,
            0.00, 4.35, 52.17,
            0.00, 0.00, 30.77
        ],
        "DAG (Adversarial)": [
            1.36, 4.08, 22.28,
            2.04, 5.72, 32.29,
            2.34, 6.87, 38.60
        ],
    }

    scores = []

    # -------------------------
    # 按固定顺序计算 mean
    # -------------------------
    for name in names:
        v = np.array(data[name])
        mean_score = v.mean()
        scores.append(mean_score)

    plt.figure(figsize=(8, 5))
    bars = plt.bar(names, scores, width=0.5)

    # 数值标注
    for bar, val in zip(bars, scores):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            val + 1.0,
            f"{val:.2f}%",
            ha='center'
        )

    plt.ylabel("Mean Violation Rate (%)")
    plt.title("MR3: Mean Violation Rate Across Perturbation Types")

    plt.xticks(rotation=20)
    plt.ylim(0, 40)
    plt.grid(axis='y', linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.savefig("mr3_violation_ranking_bar.png",
                dpi=300,
                bbox_inches="tight")
    plt.close()
# =========================
# ===== main =========
# =========================

if __name__ == "__main__":

    # ===== 你的 MR1 数据（直接填表格统计结果）：success_rate_vs_level 折线图=====
    # data_dict = {
    #     "Salt-and-Pepper": {
    #         1: (48, 738),
    #         2: (23, 738),
    #         3: (13, 738),
    #     },
    #     "Gaussian Noise": {
    #         1: (605, 738),
    #         2: (140, 738),
    #         3: (32, 738),
    #     },
    #     "Fog": {
    #         1: (736, 738),
    #         2: (732, 738),
    #         3: (720, 738),
    #     },
    #     "Rain": {
    #         1: (708, 738),
    #         2: (510, 738),
    #         3: (334, 738),
    #     },
    #     "DAG": {
    #         1: (736, 738),
    #         2: (734, 738),
    #         3: (720, 738),
    #     },
    # }

    # plot_success_rate_vs_level_MR1(data_dict)

    #plot_satisfied_rate_vs_level_MR1()
    #splot_violation_rate_vs_level_MR1() 

    plot_relative_ranking_mean_mr1()


    # ===== MR2：2个图=====
    #plot_success_rate_vs_level_MR2()
    #plot_violation_rate_vs_level_MR2()
    #plot_relative_ranking_mean_mr2()
    
    
    # ===== MR3：2个图=====

    #plot_mr3_violation_vs_level(0.9)
    #plot_mr3_violation_vs_iou_by_level(3)
    #plot_mr3_violation_ranking_bar()
                      