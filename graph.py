trial_results = {
    "Random": {
        "Bubble Sort": {"Comparisons": 45, "Swaps/Shifts": 24},
        "Selection Sort": {"Comparisons": 45, "Swaps/Shifts": 6},
        "Insertion Sort": {"Comparisons": 32, "Swaps/Shifts": 24},
    },
    "Sorted": {
        "Bubble Sort": {"Comparisons": 28, "Swaps/Shifts": 0},
        "Selection Sort": {"Comparisons": 28, "Swaps/Shifts": 0},
        "Insertion Sort": {"Comparisons": 7, "Swaps/Shifts": 0},
    },
    "Reverse": {
        "Bubble Sort": {"Comparisons": 28, "Swaps/Shifts": 28},
        "Selection Sort": {"Comparisons": 28, "Swaps/Shifts": 4},
        "Insertion Sort": {"Comparisons": 28, "Swaps/Shifts": 28},
    },
    "Nearly Sorted": {
        "Bubble Sort": {"Comparisons": 28, "Swaps/Shifts": 3},
        "Selection Sort": {"Comparisons": 28, "Swaps/Shifts": 1},
        "Insertion Sort": {"Comparisons": 10, "Swaps/Shifts": 3},
    },
}

colors = {
    "Bubble Sort": "\033[96m",     # Cyan
    "Selection Sort": "\033[95m",  # Magenta
    "Insertion Sort": "\033[93m",  # Yellow
}
reset = "\033[0m"


def plot_trial(trial_results=trial_results, max_width=40):
    algorithms = list(colors.keys())

    for metric in ["Comparisons", "Swaps/Shifts"]:
        max_val = max(
            trial_results[ds][algo][metric]
            for ds in trial_results
            for algo in algorithms
        ) or 1

        print(f"\n=-= {metric} Across 4 Trial Datasets =-=")
        legend = "  ".join(f"{colors[a]}■ {a}{reset}" for a in algorithms)
        print(f"Legend: {legend}\n")

        for dataset, algos in trial_results.items():
            print(f"[{dataset}]")
            for algo in algorithms:
                val = algos[algo][metric]
                bar_len = round((val / max_val) * max_width)
                bar = "█" * bar_len
                print(f"  {algo:<15} {colors[algo]}{bar}{reset} {val}")