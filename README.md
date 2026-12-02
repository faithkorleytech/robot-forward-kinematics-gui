# 3-DOF Planar Robot Arm: Forward Kinematics GUI

A Python desktop application that computes and visualizes the forward kinematics of a 3-degree-of-freedom (3-DOF) planar robotic arm in real time.

## Features
- **Interactive Joint Controls:** Adjust $\theta_1$, $\theta_2$, and $\theta_3$ independently via sliders within physical joint limits.
- **Real-Time 2D Visualization:** Live `matplotlib` plot embedded in a `tkinter` window showing link positions, joint locations, base origin, end-effector position, and maximum workspace reach.
- **Live Coordinate Readout:** Displays exact Cartesian coordinates $(X, Y)$ in centimeters and cumulative end-effector orientation angle $(\phi)$ in degrees.

## Project Structure
```text
├── robot_forward_kinematics_gui.py   # Main GUI and forward kinematics solver
├── requirements.txt                  # Python dependencies
└── README.md                         # Project documentation and AI usage explanation
```

## Installation and Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/faithkorleytech/robot-forward-kinematics-gui.git
   cd robot-forward-kinematics-gui
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python robot_forward_kinematics_gui.py
   ```

## Mathematical Model (Forward Kinematics)

The manipulator consists of three rigid links with fixed lengths $L_1 = 15.0\text{ cm}$, $L_2 = 12.0\text{ cm}$, and $L_3 = 8.0\text{ cm}$. Given joint angles $\theta_1, \theta_2, \theta_3$ in radians, the joint coordinates from the base $(0,0)$ to the end-effector $(x_3, y_3)$ are computed sequentially:

$$x_1 = L_1 \cos(\theta_1), \quad y_1 = L_1 \sin(\theta_1)$$

$$x_2 = x_1 + L_2 \cos(\theta_1 + \theta_2), \quad y_2 = y_1 + L_2 \sin(\theta_1 + \theta_2)$$

$$x_3 = x_2 + L_3 \cos(\theta_1 + \theta_2 + \theta_3), \quad y_3 = y_2 + L_3 \sin(\theta_1 + \theta_2 + \theta_3)$$

The end-effector orientation angle in degrees is:

$$\phi = (\theta_1 + \theta_2 + \theta_3) \bmod 360^\circ$$

## AI Assistance Disclosure

AI was used during development to accelerate boilerplate implementation and UI integration:
1. **Kinematics Solver (`compute_forward_kinematics`):** Translated the 2D planar trigonometric equations into Python using the `math` module, handling degree-to-radian conversions and cumulative joint angle summation.
2. **GUI Layout & Event Binding (`_build_ui`, `_create_slider`):** Generated the object-oriented `tkinter` layout and wired `tk.DoubleVar` slider callbacks to trigger immediate state updates.
3. **Canvas Rendering (`update_plot`):** Integrated `matplotlib` directly into the `tkinter` frame using `FigureCanvasTkAgg`, drawing the workspace boundary circle, link segments, and live coordinate labels.
