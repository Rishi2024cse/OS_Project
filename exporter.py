import csv
from datetime import datetime


def export_single_algorithm(algorithm_name, metrics):

    filename = "performance_report.csv"

    with open(filename, mode="a", newline="") as file:
        writer = csv.writer(file)

        # Write header only if file is empty
        file.seek(0, 2)
        if file.tell() == 0:
            writer.writerow([
                "Timestamp",
                "Algorithm",
                "Average Waiting Time",
                "Average Turnaround Time",
                "CPU Utilization (%)",
                "Throughput",
                "Context Switches"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            algorithm_name,
            f"{metrics['average_waiting_time']:.2f}",
            f"{metrics['average_turnaround_time']:.2f}",
            f"{metrics['cpu_utilization']:.2f}",
            f"{metrics['throughput']:.2f}",
            metrics['context_switches']
        ])

    print("\n✅ Report exported to performance_report.csv")


def export_comparison(results):

    filename = "comparison_report.csv"

    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Algorithm",
            "Average Waiting Time",
            "Average Turnaround Time",
            "CPU Utilization (%)",
            "Throughput",
            "Context Switches"
        ])

        for algo, metrics in results.items():
            writer.writerow([
                algo,
                f"{metrics['average_waiting_time']:.2f}",
                f"{metrics['average_turnaround_time']:.2f}",
                f"{metrics['cpu_utilization']:.2f}",
                f"{metrics['throughput']:.2f}",
                metrics['context_switches']
            ])

    print("\n✅ Comparison report exported to comparison_report.csv")
