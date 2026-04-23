from process import Process
from report import print_gantt_chart
from scheduler import fcfs_scheduling, sjf_scheduling
from analyzer import calculate_performance, detect_bottlenecks
from scheduler import fcfs_scheduling, sjf_scheduling, round_robin_scheduling
from analyzer import compare_algorithms
from exporter import export_single_algorithm, export_comparison
from visualizer import plot_comparison, plot_single_algorithm


def main():
    processes = []

    print("===== OS Performance Monitoring Tool =====\n")

    n = int(input("Enter number of processes: "))

    for i in range(n):
        print(f"\nEnter details for Process {i+1}")
        arrival = int(input("Arrival Time: "))
        burst = int(input("Burst Time: "))

        processes.append(Process(i + 1, arrival, burst))

    # ===============================
    # Scheduling Algorithm Selection
    # ===============================

    print("\nSelect Scheduling Algorithm:")
    print("1. FCFS (First Come First Serve)")
    print("2. SJF (Shortest Job First)")
    print("3. Round Robin")
    print("4. Compare All Algorithms")

    choice = int(input("Enter your choice: "))

    if choice == 4:

        time_quantum = int(input("Enter Time Quantum for Round Robin: "))

        results = compare_algorithms(processes, time_quantum)

        print("\n================ Algorithm Performance Comparison ================\n")

        header = (
            f"{'Algorithm':<15}"
            f"{'Avg WT':<12}"
            f"{'Avg TAT':<12}"
            f"{'CPU Util (%)':<15}"
            f"{'Throughput':<15}"
            f"{'Context Switches':<18}"
        )

        print(header)
        print("-" * len(header))

        for algo, metrics in results.items():
            print(
                f"{algo:<15}"
                f"{metrics['average_waiting_time']:<12.2f}"
                f"{metrics['average_turnaround_time']:<12.2f}"
                f"{metrics['cpu_utilization']:<15.2f}"
                f"{metrics['throughput']:<15.2f}"
                f"{metrics['context_switches']:<18}"
            )

        print("\n==================================================================")
       
        export = input("\nDo you want to export comparison report? (y/n): ")
        if export.lower() == "y":
            export_comparison(results)
        
        visualize = input("Do you want to visualize comparison graphs? (y/n): ")
        if visualize.lower() == "y":
            plot_comparison(results)

        return  # stop further execution
 # ======================================================
    # SINGLE ALGORITHM EXECUTION
    # ======================================================
    if choice == 1:
        context_switches, gantt_chart = fcfs_scheduling(processes)
        algorithm_name = "FCFS"

    elif choice == 2:
        context_switches, gantt_chart = sjf_scheduling(processes)
        algorithm_name = "SJF"
    elif choice == 3:
        time_quantum = int(input("Enter Time Quantum: "))
        context_switches, gantt_chart = round_robin_scheduling(processes, time_quantum)
        algorithm_name = "Round Robin"
    
    else:
        print("Invalid choice! Exiting program.")
        return

    # ===============================
    # Display Results
    # ===============================

    print(f"\n===== {algorithm_name} Scheduling Results =====\n")

    for p in processes:
        p.display()

    # ===============================
    # Performance Analysis
    # ===============================

    performance = calculate_performance(processes, context_switches)

    print("\n===== Performance Metrics =====\n")
    print(f"Average Waiting Time    : {performance['average_waiting_time']:.2f}")
    print(f"Average Turnaround Time : {performance['average_turnaround_time']:.2f}")
    print(f"CPU Utilization         : {performance['cpu_utilization']:.2f}%")
    print(f"Throughput              : {performance['throughput']:.2f} processes/unit time")
    print(f"Context Switches        : {performance['context_switches']}")
    
    export = input("\nDo you want to export this report? (y/n): ")

    if export.lower() == "y":
        export_single_algorithm(algorithm_name, performance)
    
    visualize = input("Do you want to visualize process graphs? (y/n): ")
    
    if visualize.lower() == "y":
        plot_single_algorithm(processes, algorithm_name)

    # ===============================
    # Gantt Chart
    # ===============================

    print_gantt_chart(gantt_chart)

    # ===============================
    # Bottleneck Detection
    # ===============================

    starving = detect_bottlenecks(processes)

    if starving:
        print("\n⚠ Potential Starvation Detected in Processes:", starving)
    else:
        print("\nNo Starvation Detected.")


if __name__ == "__main__":
    main()


