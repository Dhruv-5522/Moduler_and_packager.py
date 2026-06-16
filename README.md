# Moduler & Packager - Multi-Utility Toolkit

A Python-based menu-driven console application that provides multiple daily utility tools. This project utilizes Python's built-in modules and structured custom packages to implement reusable programming logic.

## 🚀 Features Implemented
* **Datetime Operations:** Current timestamp, calculating the exact difference between two dates, string formatting, and a real-time stopwatch & countdown timer.
* **Mathematical Tools:** Factorial, compound interest calculator, basic trigonometry functions, and area calculations for geometric shapes.
* **Random Data:** Generating random numbers, lists, secure passwords, and 6-digit OTPs.
* **UUID Generation:** Creating unique identifiers (UUID4) for user sessions or files.
* **Custom Module (`file_ops`):** Appending log histories and operation outputs into a local text file.
* **Dynamic Exploration:** Built-in dynamic analysis of modules using the `dir()` function.

## 📂 Project Architecture
The project is strictly split into separate modules to demonstrate code reusability:
* `main.py` - Contains the primary execution logic, user inputs, and user interface workflows.
* `file_ops.py` - Custom utility module dedicated entirely to handling file output operations.

## 🛠️ How to Run
1. Make sure you have Python 3.x installed on your system.
2. Keep both `main.py` and `file_ops.py` inside the exact same folder.
3. Open your terminal or VS Code, and run the main file:
   ```bash
   python main.py
