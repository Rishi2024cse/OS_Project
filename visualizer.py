import matplotlib.pyplot as plt


def plot_comparison(results):

    algorithms = list(results.keys())

    avg_waiting = [results[a]['average_waiting_time'] for a in algorithms]
    avg_turnaround = [results[a]['average_turnaround_time'] for a in algorithms]
    cpu_util = [results[a]['cpu_utilization'] for a in algorithms]
    throughput = [results[a]['throughput'] for a in algorithms]

    # 1️⃣ Average Waiting Time
    plt.figure()
    plt.bar(algorithms, avg_waiting)
    plt.title("Average Waiting Time Comparison")
    plt.xlabel("Algorithm")
    plt.ylabel("Average Waiting Time")
    plt.savefig("avg_waiting_time.png")
    plt.show()

    # 2️⃣ Average Turnaround Time
    plt.figure()
    plt.bar(algorithms, avg_turnaround)
    plt.title("Average Turnaround Time Comparison")
    plt.xlabel("Algorithm")
    plt.ylabel("Average Turnaround Time")
    plt.savefig("avg_turnaround_time.png")
    plt.show()

    # 3️⃣ CPU Utilization
    plt.figure()
    plt.bar(algorithms, cpu_util)
    plt.title("CPU Utilization Comparison")
    plt.xlabel("Algorithm")
    plt.ylabel("CPU Utilization (%)")
    plt.savefig("cpu_utilization.png")
    plt.show()

    # 4️⃣ Throughput
    plt.figure()
    plt.bar(algorithms, throughput)
    plt.title("Throughput Comparison")
    plt.xlabel("Algorithm")
    plt.ylabel("Throughput")
    plt.savefig("throughput.png")
    plt.show()

    print("\n📊 Graphs saved as PNG files in project folder.")

def plot_single_algorithm(processes, algorithm_name):

    process_ids = [f"P{p.pid}" for p in processes]
    waiting_times = [p.waiting_time for p in processes]
    turnaround_times = [p.turnaround_time for p in processes]
    completion_times = [p.completion_time for p in processes]

    # 1️⃣ Waiting Time per Process
    plt.figure()
    plt.bar(process_ids, waiting_times)
    plt.title(f"{algorithm_name} - Waiting Time per Process")
    plt.xlabel("Process")
    plt.ylabel("Waiting Time")
    plt.savefig(f"{algorithm_name}_waiting_time.png")
    plt.show()

    # 2️⃣ Turnaround Time per Process
    plt.figure()
    plt.bar(process_ids, turnaround_times)
    plt.title(f"{algorithm_name} - Turnaround Time per Process")
    plt.xlabel("Process")
    plt.ylabel("Turnaround Time")
    plt.savefig(f"{algorithm_name}_turnaround_time.png")
    plt.show()

    # 3️⃣ Completion Time per Process
    plt.figure()
    plt.bar(process_ids, completion_times)
    plt.title(f"{algorithm_name} - Completion Time per Process")
    plt.xlabel("Process")
    plt.ylabel("Completion Time")
    plt.savefig(f"{algorithm_name}_completion_time.png")
    plt.show()

    print(f"\n📊 {algorithm_name} graphs saved as PNG files.")
