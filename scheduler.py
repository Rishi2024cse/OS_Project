def fcfs_scheduling(process_list):
    process_list.sort(key=lambda x: x.arrival_time)

    current_time = 0
    context_switches = 0
    gantt_chart = []

    for i in range(len(process_list)):
        process = process_list[i]

        if current_time < process.arrival_time:
            current_time = process.arrival_time

        if i > 0:
            context_switches += 1

        start_time = current_time
        current_time += process.burst_time
        end_time = current_time

        process.completion_time = end_time
        process.turnaround_time = (
            process.completion_time - process.arrival_time
        )
        process.waiting_time = (
            process.turnaround_time - process.burst_time
        )

        gantt_chart.append((process.pid, start_time, end_time))

    return context_switches, gantt_chart
def sjf_scheduling(process_list):
    processes = process_list.copy()

    completed = []
    current_time = 0
    context_switches = 0
    gantt_chart = []

    while processes:
        # Get processes that have arrived
        available = [p for p in processes if p.arrival_time <= current_time]

        if not available:
            current_time += 1
            continue

        # Select process with smallest burst time
        shortest = min(available, key=lambda x: x.burst_time)

        if completed:
            context_switches += 1

        start_time = current_time
        current_time += shortest.burst_time
        end_time = current_time

        shortest.completion_time = end_time
        shortest.turnaround_time = (
            shortest.completion_time - shortest.arrival_time
        )
        shortest.waiting_time = (
            shortest.turnaround_time - shortest.burst_time
        )

        gantt_chart.append((shortest.pid, start_time, end_time))

        completed.append(shortest)
        processes.remove(shortest)

    return context_switches, gantt_chart
def round_robin_scheduling(process_list, time_quantum):
    from collections import deque

    processes = sorted(process_list, key=lambda x: x.arrival_time)

    ready_queue = deque()
    current_time = 0
    context_switches = 0
    gantt_chart = []
    completed_count = 0
    n = len(processes)
    i = 0  # index for arrival tracking

    while completed_count < n:

        # Add arrived processes to ready queue
        while i < n and processes[i].arrival_time <= current_time:
            ready_queue.append(processes[i])
            i += 1

        if not ready_queue:
            current_time += 1
            continue

        current_process = ready_queue.popleft()

        # Context switch if not first execution
        if gantt_chart:
            context_switches += 1

        start_time = current_time

        execution_time = min(time_quantum, current_process.remaining_time)
        current_time += execution_time
        current_process.remaining_time -= execution_time

        end_time = current_time
        gantt_chart.append((current_process.pid, start_time, end_time))

        # Add newly arrived processes during execution
        while i < n and processes[i].arrival_time <= current_time:
            ready_queue.append(processes[i])
            i += 1

        if current_process.remaining_time > 0:
            ready_queue.append(current_process)
        else:
            current_process.completion_time = current_time
            current_process.turnaround_time = (
                current_process.completion_time - current_process.arrival_time
            )
            current_process.waiting_time = (
                current_process.turnaround_time - current_process.burst_time
            )
            completed_count += 1

    return context_switches, gantt_chart

