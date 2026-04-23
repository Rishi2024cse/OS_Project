import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from process import Process
from scheduler import fcfs_scheduling, sjf_scheduling, round_robin_scheduling
from analyzer import calculate_performance, compare_algorithms
from visualizer import plot_single_algorithm, plot_comparison
from exporter import export_single_algorithm, export_comparison

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class OSSchedulerDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Nexus OS | Scheduling Performance Monitor")
        self.root.geometry("1200x800")
        
        # Professional Styling
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("Treeview.Heading", font=('Segoe UI', 10, 'bold'))
        self.style.configure("TButton", font=('Segoe UI', 9))
        self.style.configure("TLabel", font=('Segoe UI', 9))
        
        self.create_tabs()

    def create_tabs(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.sim_tab = ttk.Frame(self.notebook)
        self.gantt_tab = ttk.Frame(self.notebook)
        self.compare_tab = ttk.Frame(self.notebook)

        self.notebook.add(self.sim_tab, text="  Simulation Control  ")
        self.notebook.add(self.gantt_tab, text="  Gantt Visualizer  ")
        self.notebook.add(self.compare_tab, text="  Analytics & Benchmarks  ")

        self.create_simulation_tab()
        self.create_gantt_tab()
        self.create_comparison_tab()

    def create_simulation_tab(self):
        # Left Panel: Input & Management
        left_panel = ttk.Frame(self.sim_tab)
        left_panel.pack(side="left", fill="y", padx=20, pady=20)

        # Process Management Group
        proc_group = ttk.LabelFrame(left_panel, text=" Process Management ", padding=15)
        proc_group.pack(fill="x", pady=5)

        columns = ("PID", "Arrival", "Burst")
        self.tree = ttk.Treeview(proc_group, columns=columns, show="headings", height=10)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=80, anchor="center")
        self.tree.pack(pady=10)

        btn_frame = ttk.Frame(proc_group)
        btn_frame.pack(fill="x")
        ttk.Button(btn_frame, text="+ Add Process", command=self.add_process_dialog).pack(side="left", expand=True, fill="x", padx=2)
        ttk.Button(btn_frame, text="- Remove", command=self.delete_process).pack(side="left", expand=True, fill="x", padx=2)

        # Configuration Group
        config_group = ttk.LabelFrame(left_panel, text=" Algorithm Configuration ", padding=15)
        config_group.pack(fill="x", pady=15)

        self.algorithm_var = tk.StringVar(value="FCFS")
        algo_cb = ttk.Combobox(config_group, textvariable=self.algorithm_var, state="readonly")
        algo_cb['values'] = ("FCFS", "SJF", "RR")
        algo_cb.pack(fill="x", pady=5)

        ttk.Label(config_group, text="Time Quantum (RR Only):").pack(anchor="w")
        self.quantum_entry = ttk.Entry(config_group)
        self.quantum_entry.insert(0, "2")
        self.quantum_entry.pack(fill="x", pady=5)

        ttk.Button(left_panel, text="RUN SIMULATION", command=self.run_simulation).pack(fill="x", pady=10)
        ttk.Button(left_panel, text="Export CSV Report", command=self.export_report).pack(fill="x")

        # Right Panel: Live Output
        right_panel = ttk.Frame(self.sim_tab)
        right_panel.pack(side="right", fill="both", expand=True, padx=20, pady=20)
        
        ttk.Label(right_panel, text="Performance Metrics", font=("Segoe UI", 12, "bold")).pack(anchor="w")
        self.results_text = tk.Text(right_panel, font=("Consolas", 10), bg="#f8f9fa", relief="flat")
        self.results_text.pack(fill="both", expand=True, pady=10)

    def create_gantt_tab(self):
        self.gantt_canvas_frame = ttk.Frame(self.gantt_tab, padding=20)
        self.gantt_canvas_frame.pack(fill="both", expand=True)
        ttk.Label(self.gantt_canvas_frame, text="Run a simulation to generate Gantt Chart").pack()

    def create_comparison_tab(self):
        top_bar = ttk.Frame(self.compare_tab, padding=10)
        top_bar.pack(fill="x")
        
        ttk.Button(top_bar, text="Run Comparative Analysis", command=self.run_comparison).pack(side="left", padx=5)
        ttk.Button(top_bar, text="Export Comparison Data", command=self.export_comparison_report).pack(side="left", padx=5)

        self.compare_text = tk.Text(self.compare_tab, font=("Consolas", 10), bg="#f0f2f5", padx=10, pady=10)
        self.compare_text.pack(fill="both", expand=True, padx=20, pady=20)

    # ==============================
    # PROCESS MANAGEMENT (UPDATED)
    # ==============================

    def add_process_dialog(self):
        """Creates a modern popup to add burst and arrival times."""
        dialog = tk.Toplevel(self.root)
        dialog.title("Add New Process")
        dialog.geometry("300x250")
        dialog.resizable(False, False)
        dialog.grab_set() # Modal

        main_frame = ttk.Frame(dialog, padding=20)
        main_frame.pack(fill="both", expand=True)

        ttk.Label(main_frame, text="Arrival Time:").pack(anchor="w")
        arrival_entry = ttk.Entry(main_frame)
        arrival_entry.pack(fill="x", pady=5)
        arrival_entry.insert(0, "0")

        ttk.Label(main_frame, text="Burst Time:").pack(anchor="w")
        burst_entry = ttk.Entry(main_frame)
        burst_entry.pack(fill="x", pady=5)
        burst_entry.focus_set()

        def save():
            try:
                arr = int(arrival_entry.get())
                bst = int(burst_entry.get())
                pid = len(self.tree.get_children()) + 1
                self.tree.insert("", "end", values=(pid, arr, bst))
                dialog.destroy()
            except ValueError:
                messagebox.showerror("Input Error", "Please enter valid integers.")

        ttk.Button(main_frame, text="Confirm", command=save).pack(fill="x", pady=10)

    def delete_process(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection", "Please select a process to remove.")
            return
        for item in selected:
            self.tree.delete(item)

    def get_processes(self):
        processes = []
        for row in self.tree.get_children():
            pid, arrival, burst = self.tree.item(row)["values"]
            processes.append(Process(pid, int(arrival), int(burst)))
        return processes

    # ==============================
    # LOGIC & VISUALS
    # ==============================

    def run_simulation(self):
        processes = self.get_processes()
        algorithm = self.algorithm_var.get()

        if not processes:
            messagebox.showerror("Error", "No processes in queue.")
            return

        if algorithm == "FCFS":
            context_switches, gantt = fcfs_scheduling(processes)
        elif algorithm == "SJF":
            context_switches, gantt = sjf_scheduling(processes)
        else:
            try:
                quantum = int(self.quantum_entry.get())
            except:
                messagebox.showerror("Error", "Invalid Time Quantum.")
                return
            context_switches, gantt = round_robin_scheduling(processes, quantum)

        self.current_processes, self.current_gantt = processes, gantt
        self.current_algorithm, self.current_context = algorithm, context_switches

        performance = calculate_performance(processes, context_switches)

        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(tk.END, f"{'='*30}\n  {algorithm} EXECUTION RESULTS\n{'='*30}\n\n")
        for key, value in performance.items():
            self.results_text.insert(tk.END, f" • {key:25} : {value}\n")

        self.show_gantt_chart()
        self.notebook.select(self.gantt_tab) # Switch to Gantt tab automatically

    def show_gantt_chart(self):
        for widget in self.gantt_canvas_frame.winfo_children():
            widget.destroy()

        plt.style.use('ggplot')
        fig, ax = plt.subplots(figsize=(10, 4))

        # Modern Gantt styling
        colors = plt.cm.Paired(range(len(self.current_gantt)))
        for i, (start, end, pid) in enumerate(self.current_gantt):
            ax.barh(f"P{pid}", end - start, left=start, color=colors[i % len(colors)], edgecolor='black', alpha=0.8)

        ax.set_xlabel("Timeline (ms)")
        ax.set_title(f"Execution Timeline: {self.current_algorithm}", pad=15)
        fig.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=self.gantt_canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def export_report(self):
        if hasattr(self, "current_processes"):
            metrics = calculate_performance(self.current_processes, self.current_context)
            export_single_algorithm(self.current_algorithm, metrics)
            messagebox.showinfo("Export", "Simulation results saved successfully.")
        else:
            messagebox.showerror("Error", "No active simulation data to export.")

    def run_comparison(self):
        processes = self.get_processes()
        if not processes:
            messagebox.showerror("Error", "Process list is empty.")
            return

        results = compare_algorithms(processes)
        self.current_comparison = results
        self.compare_text.delete(1.0, tk.END)

        header = f"{'Algorithm':<15} | {'Avg Turnaround':<15} | {'Avg Waiting':<15} | {'Switches':<10}\n"
        self.compare_text.insert(tk.END, header + "-"*60 + "\n")

        for algo, metrics in results.items():
            line = f"{algo:<15} | {metrics.get('Average Turnaround Time', 0):<15.2f} | {metrics.get('Average Waiting Time', 0):<15.2f} | {metrics.get('Context Switches', 0):<10}\n"
            self.compare_text.insert(tk.END, line)

        plot_comparison(results)

    def export_comparison_report(self):
        if hasattr(self, "current_comparison"):
            export_comparison(self.current_comparison)
            messagebox.showinfo("Export", "Comparative analytics exported.")
        else:
            messagebox.showerror("Error", "Run comparison analysis first.")

if __name__ == "__main__":
    root = tk.Tk()
    app = OSSchedulerDashboard(root)
    root.mainloop()