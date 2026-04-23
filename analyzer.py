import copy
from scheduler import fcfs_scheduling, sjf_scheduling, round_robin_scheduling
def calculate_performance(process_list, context_switches):
    total_waiting_time = 0
    total_turnaround_time = 0
    total_burst_time = 0

    n = len(process_list)

    for process in process_list:
        total_waiting_time += process.waiting_time
        total_turnaround_time += process.turnaround_time
        total_burst_time += process.burst_time

    average_waiting_time = total_waiting_time / n
    average_turnaround_time = total_turnaround_time / n

    # Total time = completion time of last process
    total_time = max(p.completion_time for p in process_list)

    cpu_utilization = (total_burst_time / total_time) * 100
    throughput = n / total_time

    return {
        "average_waiting_time": average_waiting_time,
        "average_turnaround_time": average_turnaround_time,
        "cpu_utilization": cpu_utilization,
        "throughput": throughput,
        "context_switches": context_switches
    }
def detect_bottlenecks(process_list, threshold=5):
    starvation_processes = []

    for process in process_list:
        if process.waiting_time > threshold:
            starvation_processes.append(process.pid)

    return starvation_processes
def compare_algorithms(process_list, time_quantum=2):

    results = {}

    # FCFS
    fcfs_copy = copy.deepcopy(process_list)
    cs, _ = fcfs_scheduling(fcfs_copy)
    results["FCFS"] = calculate_performance(fcfs_copy, cs)

    # SJF
    sjf_copy = copy.deepcopy(process_list)
    cs, _ = sjf_scheduling(sjf_copy)
    results["SJF"] = calculate_performance(sjf_copy, cs)

    # Round Robin
    rr_copy = copy.deepcopy(process_list)
    cs, _ = round_robin_scheduling(rr_copy, time_quantum)
    results["Round Robin"] = calculate_performance(rr_copy, cs)

    return results