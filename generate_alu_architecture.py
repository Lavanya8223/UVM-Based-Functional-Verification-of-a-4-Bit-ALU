
from graphviz import Digraph
from pathlib import Path

# Output folder
output_dir = Path(r"E:\UVM_verification\ALU_Verification")
output_dir.mkdir(parents=True, exist_ok=True)

# Create architecture diagram
dot = Digraph(
    "ALU_UVM_Architecture",
    format="png",
    engine="dot"
)

dot.attr(
    rankdir="TB",
    splines="ortho",
    nodesep="0.45",
    ranksep="0.65",
    bgcolor="white",
    pad="0.3",
    label="UVM-Based Functional Verification of a 4-Bit ALU",
    labelloc="t",
    fontsize="22",
    fontname="Arial Bold"
)

dot.attr("node",
         shape="box",
         style="rounded,filled",
         fontname="Arial",
         fontsize="11",
         margin="0.18,0.12")

dot.attr("edge",
         fontname="Arial",
         fontsize="9",
         arrowsize="0.8")

# UVM hierarchy
with dot.subgraph(name="cluster_test") as test:
    test.attr(label="UVM TESTBENCH",
              style="rounded",
              color="#64748b",
              fontsize="14")

    test.node("test", "ALU TEST\nalu_test",
              fillcolor="#bfdbfe")

    test.node("env", "UVM ENVIRONMENT\nalu_env",
              fillcolor="#bfdbfe")

    test.node("agent", "UVM AGENT\nalu_agent",
              fillcolor="#c7d2fe")

    test.node("sequencer", "SEQUENCER\nalu_sequencer",
              fillcolor="#ddd6fe")

    test.node("driver", "DRIVER\nalu_driver",
              fillcolor="#ddd6fe")

    test.node("monitor", "MONITOR\nalu_monitor",
              fillcolor="#ddd6fe")

    test.node("scoreboard", "SCOREBOARD\nalu_scoreboard",
              fillcolor="#bbf7d0")

    test.node("coverage", "FUNCTIONAL COVERAGE\nalu_coverage",
              fillcolor="#f5d0fe")

    test.edge("test", "env", label="creates")
    test.edge("env", "agent", label="creates")
    test.edge("env", "scoreboard", label="creates")
    test.edge("env", "coverage", label="creates")

    test.edge("agent", "sequencer")
    test.edge("agent", "driver")
    test.edge("agent", "monitor")

# Sequence
dot.node("sequence", "ALU SEQUENCE\nalu_sequence",
         fillcolor="#fde68a")

dot.edge("test", "sequence", label="starts")
dot.edge("sequence", "sequencer",
         label="sequence items")

# DUT and interface
dot.node("interface", "ALU INTERFACE\nalu_if",
         fillcolor="#fed7aa")

dot.node("dut", "4-BIT ALU DUT\nalu_4bit",
         fillcolor="#86efac",
         penwidth="2")

dot.edge("driver", "interface",
         label="drives A, B, sel, cin")

dot.edge("interface", "dut",
         label="input signals")

dot.edge("dut", "interface",
         label="out, cout, zero")

dot.edge("interface", "monitor",
         label="samples signals",
         style="dashed")

# Analysis connections
dot.edge("monitor", "scoreboard",
         label="analysis port: checking",
         color="#16a34a",
         penwidth="2")

dot.edge("monitor", "coverage",
         label="analysis port: sampling",
         color="#9333ea",
         penwidth="2")

# Render PNG
output_file = dot.render(
    filename=str(output_dir / "ALU_UVM_Architecture"),
    cleanup=True
)

print("\n======================================")
print(" UVM ARCHITECTURE GENERATED SUCCESSFULLY")
print("======================================")
print("PNG File:", output_file)
print("======================================")
