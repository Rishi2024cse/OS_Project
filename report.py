def print_gantt_chart(gantt_chart):
    print("\n===== Gantt Chart =====\n")

    # Print process blocks
    for pid, start, end in gantt_chart:
        print(f"| P{pid} ", end="")

    print("|")

    # Print time markers
    print("0", end=" ")
    for pid, start, end in gantt_chart:
        print(f"   {end}", end=" ")

    print("\n")
