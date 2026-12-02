from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import tkinter as tk
from tkinter import ttk
import math
import matplotlib
matplotlib.use("TkAgg")


class ForwardKinematicsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("3-DOF Planar Robot Arm — Forward Kinematics")
        self.root.geometry("950x620")
        self.root.resizable(False, False)

        # Link lengths (in cm)
        self.L1 = 15.0
        self.L2 = 12.0
        self.L3 = 8.0

        # Joint angles (in degrees)
        self.theta1 = tk.DoubleVar(value=30.0)
        self.theta2 = tk.DoubleVar(value=45.0)
        self.theta3 = tk.DoubleVar(value=-30.0)

        self._build_ui()
        self.update_plot()

    def _build_ui(self):
        # Left panel for controls
        control_frame = ttk.Frame(self.root, padding=20)
        control_frame.pack(side=tk.LEFT, fill=tk.Y)

        ttk.Label(
            control_frame,
            text="Joint Angle Controls",
            font=("Segoe UI", 14, "bold")
        ).pack(anchor="w", pady=(0, 15))

        # Joint 1 Slider
        self._create_slider(
            control_frame, "Joint 1 (θ1) [deg]:", self.theta1, -180, 180)
        # Joint 2 Slider
        self._create_slider(
            control_frame, "Joint 2 (θ2) [deg]:", self.theta2, -150, 150)
        # Joint 3 Slider
        self._create_slider(
            control_frame, "Joint 3 (θ3) [deg]:", self.theta3, -150, 150)

        # Reset Button
        reset_btn = ttk.Button(
            control_frame, text="Reset to Home (0°)", command=self.reset_joints)
        reset_btn.pack(fill=tk.X, pady=(15, 25))

        # Readout Section
        ttk.Label(
            control_frame,
            text="Forward Kinematics Output",
            font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", pady=(0, 10))

        self.pos_label = ttk.Label(
            control_frame, text="", font=("Consolas", 11))
        self.pos_label.pack(anchor="w", pady=5)

        self.params_label = ttk.Label(
            control_frame,
            text=f"Link Lengths:\n  L1 = {self.L1} cm\n  L2 = {self.L2} cm\n  L3 = {self.L3} cm",
            font=("Consolas", 10),
            foreground="#555555"
        )
        self.params_label.pack(anchor="w", pady=(20, 0))

        # Right panel for Matplotlib canvas
        plot_frame = ttk.Frame(self.root, padding=10)
        plot_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.fig = Figure(figsize=(6, 6), dpi=100)
        self.ax = self.fig.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.fig, master=plot_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def _create_slider(self, parent, label_text, variable, min_val, max_val):
        frame = ttk.Frame(parent)
        frame.pack(fill=tk.X, pady=8)

        header = ttk.Frame(frame)
        header.pack(fill=tk.X)
        ttk.Label(header, text=label_text, font=(
            "Segoe UI", 10)).pack(side=tk.LEFT)
        val_label = ttk.Label(
            header, text=f"{variable.get():.1f}°", font=("Consolas", 10, "bold"))
        val_label.pack(side=tk.RIGHT)

        def on_slide(val):
            val_label.config(text=f"{float(val):.1f}°")
            self.update_plot()

        slider = ttk.Scale(
            frame,
            from_=min_val,
            to=max_val,
            orient=tk.HORIZONTAL,
            variable=variable,
            command=on_slide
        )
        slider.pack(fill=tk.X, pady=(4, 0))

    def compute_forward_kinematics(self):
        # Convert degrees to radians
        t1 = math.radians(self.theta1.get())
        t2 = math.radians(self.theta2.get())
        t3 = math.radians(self.theta3.get())

        # Joint 0 (Base)
        x0, y0 = 0.0, 0.0

        # Joint 1 (End of Link 1)
        x1 = self.L1 * math.cos(t1)
        y1 = self.L1 * math.sin(t1)

        # Joint 2 (End of Link 2)
        x2 = x1 + self.L2 * math.cos(t1 + t2)
        y2 = y1 + self.L2 * math.sin(t1 + t2)

        # End-Effector (End of Link 3)
        x3 = x2 + self.L3 * math.cos(t1 + t2 + t3)
        y3 = y2 + self.L3 * math.sin(t1 + t2 + t3)

        # Total orientation angle in degrees
        phi = (self.theta1.get() + self.theta2.get() + self.theta3.get()) % 360

        return [(x0, y0), (x1, y1), (x2, y2), (x3, y3)], phi

    def update_plot(self):
        points, phi = self.compute_forward_kinematics()
        xs = [p[0] for p in points]
        ys = [p[1] for p in points]

        self.ax.clear()

        # Draw workspace boundary circle
        max_reach = self.L1 + self.L2 + self.L3
        workspace = matplotlib.patches.Circle(
            (0, 0), max_reach, fill=False, linestyle="--", edgecolor="#cccccc", label="Max Reach"
        )
        self.ax.add_patch(workspace)

        # Plot robot links and joints
        self.ax.plot(xs, ys, "-o", color="#1f77b4",
                     linewidth=4, markersize=8, label="Links")
        # Highlight base and end-effector
        self.ax.plot(xs[0], ys[0], "s", color="#2ca02c",
                     markersize=11, label="Base (0,0)")
        self.ax.plot(xs[-1], ys[-1], "D", color="#d62728",
                     markersize=10, label="End-Effector")

        # Configure plot appearance
        limit = max_reach + 5
        self.ax.set_xlim(-limit, limit)
        self.ax.set_ylim(-limit, limit)
        self.ax.set_aspect("equal")
        self.ax.grid(True, linestyle=":", alpha=0.6)
        self.ax.set_xlabel("X Position (cm)")
        self.ax.set_ylabel("Y Position (cm)")
        self.ax.set_title("2D Planar Robot Arm Configuration")
        self.ax.legend(loc="upper right", fontsize=8)

        self.canvas.draw()

        # Update numerical readout
        ex, ey = points[-1]
        self.pos_label.config(
            text=(
                f"End-Effector X: {ex:6.2f} cm\n"
                f"End-Effector Y: {ey:6.2f} cm\n"
                f"Orientation φ : {phi:6.1f}°"
            )
        )

    def reset_joints(self):
        self.theta1.set(0.0)
        self.theta2.set(0.0)
        self.theta3.set(0.0)
        # Trigger UI refresh by resetting sliders visually
        for widget in self.root.winfo_children():
            widget.destroy()
        self._build_ui()
        self.update_plot()


if __name__ == "__main__":
    root = tk.Tk()
    app = ForwardKinematicsApp(root)
    root.mainloop()
