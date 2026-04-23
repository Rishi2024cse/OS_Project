class Process:
    def __init__(self, pid, arrival_time, burst_time):
        # Basic process information
        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time

        self.remaining_time = burst_time

        # These will be calculated later by scheduler
        self.completion_time = 0
        self.waiting_time = 0
        self.turnaround_time = 0

    def display(self):
        print(f"Process {self.pid}:")
        print(f"  Arrival Time     : {self.arrival_time}")
        print(f"  Burst Time       : {self.burst_time}")
        print(f"  Completion Time  : {self.completion_time}")
        print(f"  Waiting Time     : {self.waiting_time}")
        print(f"  Turnaround Time  : {self.turnaround_time}")
        print("------------------------------------")
