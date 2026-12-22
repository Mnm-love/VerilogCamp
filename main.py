import os
import shutil
import subprocess
import tempfile
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

# Ensure C:\iverilog\bin is in PATH for this server process
if os.path.exists(r"C:\iverilog\bin"):
    os.environ["PATH"] += os.pathsep + r"C:\iverilog\bin"

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class SimRequest(BaseModel):
    design: str
    testbench: str

def parse_vcd(vcd_text: str):
    signals = {}
    changes = []
    current_time = 0
    in_defs = True

    for line in vcd_text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("$var"):
            parts = line.split()
            if len(parts) >= 5:
                size = int(parts[2])
                symbol = parts[3]
                name = parts[4]
                signals[symbol] = {"name": name, "size": size, "values": {}}
        elif line.startswith("$enddefinitions"):
            in_defs = False
        elif not in_defs:
            if line.startswith("#"):
                current_time = int(line[1:])
                if current_time not in changes:
                    changes.append(current_time)
            elif line[0] in ("0", "1", "x", "z"):
                val, sym = line[0], line[1:]
                if sym in signals:
                    signals[sym]["values"][current_time] = val
            elif line.startswith("b"):
                parts = line.split()
                if len(parts) == 2:
                    val, sym = parts[0][1:], parts[1]
                    if sym in signals:
                        hex_val = hex(int(val, 2))[2:] if set(val) <= {"0", "1"} else val
                        signals[sym]["values"][current_time] = hex_val

    changes.sort()
    result = []
    for sym, info in signals.items():
        timeline = []
        last_val = "x"
        for t in changes:
            if t in info["values"]:
                last_val = info["values"][t]
            timeline.append({"time": t, "val": last_val})
        result.append({"name": info["name"], "size": info["size"], "timeline": timeline})
    return {"times": changes, "signals": result}

@app.post("/simulate")
def simulate(req: SimRequest):
    iverilog_exe = shutil.which("iverilog") or (r"C:\iverilog\bin\iverilog.exe" if os.path.exists(r"C:\iverilog\bin\iverilog.exe") else None)
    vvp_exe = shutil.which("vvp") or (r"C:\iverilog\bin\vvp.exe" if os.path.exists(r"C:\iverilog\bin\vvp.exe") else None)

    if not iverilog_exe or not vvp_exe:
        return {"success": False, "log": "Error: iverilog.exe not found in C:\\iverilog\\bin.", "wave": None}

    with tempfile.TemporaryDirectory() as tmpdir:
        design_path = os.path.join(tmpdir, "design.sv")
        tb_path = os.path.join(tmpdir, "testbench.sv")
        out_vvp = os.path.join(tmpdir, "sim.vvp")
        vcd_path = os.path.join(tmpdir, "dump.vcd")

        with open(design_path, "w") as f:
            f.write(req.design)
        with open(tb_path, "w") as f:
            f.write(req.testbench)

        compile_proc = subprocess.run(
            [iverilog_exe, "-g2012", "-o", out_vvp, design_path, tb_path],
            capture_output=True, text=True
        )
        if compile_proc.returncode != 0:
            return {"success": False, "log": compile_proc.stderr, "wave": None}

        run_proc = subprocess.run(
            [vvp_exe, out_vvp], cwd=tmpdir, capture_output=True, text=True, timeout=5
        )
        log_output = run_proc.stdout + run_proc.stderr

        wave_data = None
        if os.path.exists(vcd_path):
            with open(vcd_path, "r") as f:
                wave_data = parse_vcd(f.read())

        return {"success": True, "log": log_output, "wave": wave_data}

@app.get("/", response_class=HTMLResponse)
def index():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()
