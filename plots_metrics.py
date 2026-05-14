import matplotlib.pyplot as plt

def plot_detection_performance():

    levels = [1, 2, 3]

    # -------------------------
    # Data
    # -------------------------
    data = {
        "Rain": {
            "Precision": [0.952, 0.804, 0.721],
            "Recall": [0.927, 0.590, 0.444],
            "mAP@0.5": [0.962, 0.672, 0.511],
            "mAP@0.5:0.95": [0.736, 0.444, 0.294],
        },
        "Fog": {
            "Precision": [0.980, 0.984, 0.957],
            "Recall": [0.978, 0.953, 0.929],
            "mAP@0.5": [0.991, 0.984, 0.967],
            "mAP@0.5:0.95": [0.822, 0.801, 0.765],
        },
        "Gaussian Noise": {
            "Precision": [0.881, 0.669, 0.098],
            "Recall": [0.662, 0.150, 0.077],
            "mAP@0.5": [0.771, 0.227, 0.097],
            "mAP@0.5:0.95": [0.563, 0.144, 0.057],
        },
        "Salt-and-Pepper": {
            "Precision": [0.316, 0.302, 0.245],
            "Recall": [0.173, 0.0873, 0.0563],
            "mAP@0.5": [0.266, 0.202, 0.157],
            "mAP@0.5:0.95": [0.179, 0.137, 0.104],
        },
        "DAG": {
            "Precision": [0.929, 0.896, 0.895],
            "Recall": [0.935, 0.925, 0.879],
            "mAP@0.5": [0.961, 0.937, 0.920],
            "mAP@0.5:0.95": [0.757, 0.717, 0.686],
        }
    }

    metrics = ["Precision", "Recall", "mAP@0.5", "mAP@0.5:0.95"]

    # -------------------------
    # plot each metric
    # -------------------------
    for metric in metrics:

        plt.figure(figsize=(8, 5))

        for method, values in data.items():
            plt.plot(
                levels,
                values[metric],
                marker='o',
                linewidth=2,
                label=method
            )

        plt.xlabel("Perturbation Level")
        plt.ylabel(metric)
        plt.title(f"{metric} under Different Perturbations")

        plt.xticks(levels)
        plt.ylim(0, 1.05)
        plt.grid(True, linestyle='--', alpha=0.5)
        plt.legend()

        plt.tight_layout()
        if metric=="mAP@0.5:0.95":
            metric="mAP@avg"
        plt.savefig(f"{metric}_plot.png", dpi=300, bbox_inches="tight")
        plt.close()

def plot_precision_recall_scatter():

    data = {
        "Rain": [(0.927, 0.952), (0.590, 0.804), (0.444, 0.721)],
        "Fog": [(0.978, 0.980), (0.953, 0.984), (0.929, 0.957)],
        "Gaussian": [(0.662, 0.881), (0.150, 0.669), (0.077, 0.098)],
        "Salt-Pepper": [(0.173, 0.316), (0.0873, 0.302), (0.0563, 0.245)],
        "DAG": [(0.935, 0.929), (0.925, 0.896), (0.879, 0.895)],
    }

    plt.figure(figsize=(6, 6))

    for method, points in data.items():
        recall = [p[0] for p in points]
        precision = [p[1] for p in points]

        plt.scatter(recall, precision, label=method)

        # optional: connect levels
        plt.plot(recall, precision)

    plt.xlabel("Recall")
    plt.ylabel("Precision")
    plt.title("Precision vs Recall under Perturbations")

    plt.xlim(0, 1)
    plt.ylim(0, 1)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()

    plt.tight_layout()
    plt.savefig("precision_recall_scatter.png", dpi=300)
    plt.close()


if __name__ == "__main__":
    plot_precision_recall_scatter()


    #plot_detection_performance()