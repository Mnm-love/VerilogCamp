# VerilogCamp
An open-source, zero-setup browser Verilog/SystemVerilog simulator &amp; VCD waveform viewer powered by Icarus Verilog and FastAPI—built for accessible VLSI education.
# ⚡ VerilogCamp — Browser-Based VLSI & RTL Simulator

**VerilogCamp** is a lightweight, open-source web simulator for **Verilog and SystemVerilog** built with **FastAPI**, **Icarus Verilog (`iverilog`)**, and a custom **HTML5 SVG VCD Waveform Renderer**. 

Designed to eliminate heavy EDA installation barriers and institutional license gates, VerilogCamp allows engineering students and researchers to write, compile, simulate, and visually verify digital hardware designs directly in any browser.

---

## ✨ Key Features
* **Zero-Setup RTL Simulation:** Compiles and executes SystemVerilog/Verilog (`-g2012`) in isolated temporary environments using `iverilog` and `vvp`.
* **Custom VCD-to-SVG Waveform Engine:** Parses `.vcd` (Value Change Dump) simulation outputs on the backend and renders interactive single-bit signals and multi-bit hexadecimal buses natively in the browser—with zero external CDN dependencies.
* **Built-In Reference Design (4-Bit ALU):** Pre-loaded with a synthesizable 4-bit Arithmetic Logic Unit (8 arithmetic/logic opcodes + `CarryOut` and `Zero` flags) and a self-checking verification testbench.
* **Real-Time Console Logging:** Displays compilation diagnostics, `$display` verification logs, and simulation timestamps immediately alongside timing diagrams.

---

## 🛠️ Architecture & Tech Stack
* **Simulation Engine:** Icarus Verilog (`iverilog` + `vvp`)
* **Backend API & VCD Parser:** Python 3, FastAPI, Uvicorn
* **Frontend & Waveform Viewer:** HTML5, CSS3, Vanilla JavaScript, Custom SVG Renderer

---

## 🚀 Quick Start (Local Setup)

### 1. Prerequisites
* **Python 3.10+**
* **Icarus Verilog (`iverilog`)** installed and added to your system `PATH`

### 2. Installation & Run
```bash
# Clone the repository
git clone https://github.com
cd VerilogCamp

# Install backend dependencies
pip install fastapi uvicorn

# Start the local simulation server
python -m uvicorn main:app --reload
```
Open **`http://127.0.0.1:8000`** in your browser and click **▶ Run Simulation**.

---

## 🗺️ Roadmap
* [ ] Interactive curriculum dropdown (Logic Gates, Multiplexers, Adders, Finite State Machines)
* [ ] Docker sandboxing for multi-user public cloud deployment
* [ ] Zoom, cursor measurement, and radix toggle (Binary / Hex / Decimal) on the SVG waveform viewer

---

## 👨‍💻 Author
Developed by **Keyla** — Electrical & Computer Engineering Graduate | VLSI & Digital Systems Enthusiast
