
# ⚡ UVM-Based Functional Verification of a 4-Bit ALU

<p align="center">
  <img src="https://img.shields.io/badge/RTL-Verilog-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Verification-SystemVerilog-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Methodology-UVM%201.2-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Simulator-QuestaSim-red?style=for-the-badge" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Functional_Coverage-100%25-brightgreen?style=flat-square" />
  <img src="https://img.shields.io/badge/Design-4--Bit_ALU-purple?style=flat-square" />
  <img src="https://img.shields.io/badge/Project-ASIC_Verification-blue?style=flat-square" />
</p>

<p align="center">
  <b>Design | Verify | Analyze</b><br/>
  Transaction-Based Functional Verification Using SystemVerilog and UVM
</p>

---

## 📌 1. Project Overview

This project presents the RTL design and UVM-based functional verification of a **4-bit Arithmetic Logic Unit (ALU)** using Verilog HDL, SystemVerilog, and Universal Verification Methodology (UVM).

The ALU is a fundamental digital design component that performs arithmetic and bitwise logical operations on two input operands based on an operation-select signal (opcode).

A modular UVM verification environment is developed to systematically verify the functional behavior of the ALU. The environment uses transaction-based stimulus generation, driver-monitor communication, automated scoreboard checking, and functional coverage analysis.

The complete verification process is performed using **QuestaSim 10.7c with UVM 1.2**.

### 🎯 Project Highlights

- 4-bit ALU RTL design using Verilog HDL.
- Modular UVM 1.2 verification architecture.
- Transaction-based stimulus generation.
- Automated expected-versus-actual result checking.
- Functional coverage collection and analysis.
- Simulation waveform analysis using QuestaSim.
- Achieved 100% of the implemented functional coverage goals.

---

## 🎯 2. Project Objectives

1. Design a 4-bit Arithmetic Logic Unit supporting arithmetic and logical operations.
2. Develop a reusable and modular UVM verification environment.
3. Generate and execute ALU transactions using SystemVerilog sequences.
4. Implement driver and monitor components for DUT communication.
5. Develop a scoreboard for automated functional checking.
6. Implement functional coverage to evaluate verification completeness.
7. Analyze simulation results and identify potential functional issues.

---

## ⚙️ 3. ALU Design Architecture

The Arithmetic Logic Unit receives two 4-bit input operands, A and B, along with an opcode that determines the operation to be performed.

The selected operation is executed by the combinational logic, and the corresponding result is generated at the output.

### ALU Block Diagram

<!-- Add your actual ALU block diagram here -->

### Input and Output Description

| Signal | Width | Description |
|:---|:---:|:---|
| A | 4-bit | First input operand |
| B | 4-bit | Second input operand |
| Opcode | As defined in RTL | Selects ALU operation |
| Result | As defined in RTL | Computed ALU output |
| Carry | 1-bit, if implemented | Carry status |
| Zero | 1-bit, if implemented | Zero-result status |

### Supported ALU Operations

The following table illustrates the operation mapping. Ensure that it matches your actual RTL implementation.

| Opcode | Operation | Function |
|:---:|:---|:---|
| 000 | ADD | Arithmetic addition |
| 001 | SUB | Arithmetic subtraction |
| 010 | AND | Bitwise AND |
| 011 | OR | Bitwise OR |
| 100 | XOR | Bitwise XOR |
| 101 | NOT | Bitwise inversion |
| 110 | Shift Left | Logical left shift |
| 111 | Shift Right | Logical right shift |

---

## 🏗️ 4. UVM Verification Architecture

The verification environment follows a modular, transaction-based UVM architecture.

Each UVM component performs a specific verification task, making the environment easier to maintain, debug, and extend.
<img width="835" height="557" alt="image" src="https://github.com/user-attachments/assets/0f21e40f-c0ad-4adb-9843-fa4345a8158d" />

### 4.1 UVM Architecture Block Diagram

```mermaid
flowchart TB
    T["UVM TEST"] --> E["UVM ENVIRONMENT"]
    E --> A["UVM AGENT"]

    subgraph AGENT["ACTIVE UVM AGENT"]
        S["SEQUENCE"] --> SQ["SEQUENCER"]
        SQ --> D["DRIVER"]
        D --> IF["ALU INTERFACE"]
        IF --> DUT["4-BIT ALU DUT"]
        DUT --> M["MONITOR"]
    end

    M --> SB["SCOREBOARD"]
    M --> COV["FUNCTIONAL COVERAGE"]

    style T fill:#dbeafe,stroke:#2563eb,color:#111827
    style E fill:#dbeafe,stroke:#2563eb,color:#111827
    style A fill:#e0e7ff,stroke:#4f46e5,color:#111827
    style DUT fill:#dcfce7,stroke:#16a34a,color:#111827
    style SB fill:#fef3c7,stroke:#d97706,color:#111827
    style COV fill:#fce7f3,stroke:#db2777,color:#111827
```


### 4.2 UVM Component Description

| Component | Responsibility |
|:---|:---|
| UVM Test | Creates and configures the verification environment |
| UVM Environment | Integrates the agent and checking components |
| UVM Agent | Groups the sequencer, driver, and monitor |
| Transaction | Defines ALU input and output transaction data |
| Sequence | Generates test transactions |
| Sequencer | Controls the flow of sequence items |
| Driver | Applies transactions to the ALU interface |
| Monitor | Observes DUT inputs and outputs |
| Scoreboard | Checks expected and actual ALU results |
| Coverage | Collects functional coverage information |

### 4.3 Transaction Flow

**Stimulus Generation:** The sequence creates transaction objects containing operand values and the selected opcode.

**Transaction Control:** The sequencer manages the sequence-item flow and sends transactions to the driver.

**DUT Interaction:** The driver retrieves transactions and applies input signals to the ALU through the virtual interface.

**Output Monitoring:** The monitor observes the DUT interface and captures the applied inputs and generated outputs.

**Functional Checking:** The scoreboard independently calculates the expected result and compares it with the actual DUT output.

**Coverage Collection:** The coverage component samples observed transactions and records the coverage points defined in the verification model.

### 4.4 Verification Data Flow

```mermaid
flowchart LR
    A["Sequence"] --> B["Sequencer"]
    B --> C["Driver"]
    C --> D["ALU DUT"]
    D --> E["Monitor"]
    E --> F["Scoreboard"]
    E --> G["Coverage"]
    F --> H["PASS / FAIL"]
    G --> I["Coverage Report"]
```

---

## 🔬 5. Verification Methodology

The project uses a UVM-based transaction-level verification approach.

### Verification Process

1. Initialize the UVM testbench.
2. Create the verification environment and its components.
3. Generate input transactions through sequences.
4. Transfer transactions using the sequencer.
5. Apply stimulus to the DUT through the driver.
6. Execute the selected ALU operation.
7. Capture DUT inputs and outputs through the monitor.
8. Calculate expected results and compare them using the scoreboard.
9. Sample functional coverage.
10. Complete the simulation and analyze the verification results.

### Verification Flowchart

<img width="824" height="900" alt="ALU_UVM_Architecture" src="https://github.com/user-attachments/assets/c60edce1-77d6-4db6-8f81-e4e4bf7d8b2b" />


## 🧪 6. Verification Strategy

The verification environment is designed to check the functional behavior of the ALU.

| Verification Area | Verification Activity |
|:---|:---|
| Arithmetic Operations | Check addition and subtraction |
| Logical Operations | Check AND, OR, XOR, and NOT |
| Shift Operations | Verify left and right shift behavior |
| Operand Testing | Apply different combinations of input operands |
| Scoreboard Checking | Compare expected and actual results |
| Functional Coverage | Measure implemented coverage points |
| Waveform Analysis | Inspect input and output signal transitions |

### Scoreboard Verification

The scoreboard performs automated checking by comparing:

- Expected ALU output calculated from transaction inputs.
- Actual ALU output captured from the DUT.

The comparison determines whether the DUT behavior matches the expected functionality.

### Functional Coverage

Functional coverage evaluates whether the intended verification scenarios have been exercised.

The coverage model may include:

- Opcode coverage.
- Operand coverage.
- Operation-specific scenarios.
- Cross coverage between selected operations and input conditions, if implemented.

---

## 💻 7. Tools and Technologies

| Tool / Technology | Version | Application |
|:---|:---|:---|
| Verilog HDL | — | RTL design |
| SystemVerilog | — | Verification coding |
| UVM | 1.2 | Verification methodology |
| QuestaSim | 10.7c | Compilation and simulation |
| Windows | — | Development environment |

---

## 📂 8. Repository Structure

```text
UVM-Based-Functional-Verification-of-a-4-Bit-ALU/
│
├── RTL/
│   └── alu_4bit.v
│
├── testbench/
│   ├── alu_interface.sv
│   └── alu_uvm_tb.sv
│
├── uvm/
│   ├── alu_transaction.sv
│   ├── alu_sequence.sv
│   ├── alu_sequencer.sv
│   ├── alu_driver.sv
│   ├── alu_monitor.sv
│   ├── alu_scoreboard.sv
│   ├── alu_coverage.sv
│   ├── alu_agent.sv
│   ├── alu_env.sv
│   └── alu_test.sv
│
├── simulation/
│   ├── compile.do
│   ├── simulate.do
│   └── waveform.do
│
├── waveforms/
│   └── ALU_Main_Waveform.png
│
├── coverage/
│   ├── coverage_summary.png
│   └── alu_coverage.ucdb
│
├── documentation/
│   ├── ALU_UVM_Verification_Report.pdf
│   ├── Block_Diagram.png
│   ├── UVM_Architecture.png
│   └── Flowchart.png
│
├── results/
│   ├── simulation_log.txt
│   └── verification_summary.txt
│
├── README.md
├── .gitignore
└── LICENSE
```

---

## ▶️ 9. Simulation and Execution

The project is simulated using QuestaSim 10.7c.

### Step 1: Open Project Directory

```tcl
cd E:/UVM_verification/ALU_Verification
```

### Step 2: Compile RTL Design

```tcl
vlog alu_4bit.v
```

### Step 3: Compile UVM Verification Files

```tcl
vlog -mfcu -L uvm -work work +incdir+E:/QuestaSim/verilog_src/uvm-1.2/src alu_transaction.sv alu_sequence.sv alu_sequencer.sv alu_driver.sv alu_monitor.sv alu_scoreboard.sv alu_coverage.sv alu_agent.sv alu_env.sv alu_test.sv alu_uvm_tb.sv
```

### Step 4: Load Simulation

```tcl
vsim -suppress 3009 -voptargs=+acc -L uvm work.alu_uvm_tb
```

### Step 5: Run Simulation

```tcl
run -all
```

### Step 6: Save Coverage Database

```tcl
coverage save alu_coverage.ucdb
```

### Step 7: Generate HTML Coverage Report

```tcl
vcover report -html -cvg -htmldir alu_coverage_report alu_coverage.ucdb
```

**Note:** Update file paths and hierarchy names according to the actual repository layout. The compilation command assumes the source files are available in the current working directory.

---

## 📊 10. Simulation Results and Analysis

### 10.1 Main Simulation Waveform

The waveform viewer is used to analyze the ALU input operands, opcode selection, and output response during simulation.

<img width="950" alt="ALU Main Simulation Waveform" src="https://github.com/user-attachments/assets/a2c72518-1018-4cc7-a4a2-c73fc74145b4" />

### 10.2 UVM Simulation Output

The QuestaSim transcript displays UVM execution messages, verification progress, and simulation completion status.

<img width="950" alt="UVM Simulation Output" src="https://github.com/user-attachments/assets/42eea506-a7b4-491b-be6b-5f37a28de537" />

### 10.3 Functional Coverage Report

Functional coverage is analyzed using the coverage database generated after simulation.

<img width="950" alt="Functional Coverage Report" src="https://github.com/user-attachments/assets/519e34eb-4db2-48b1-94fd-40cf17c74a7d" />

---

## 🏆 11. Verification Results

| Parameter | Result |
|:---|:---|
| RTL Compilation | Successful |
| UVM Compilation | Successful |
| UVM Simulation | Completed |
| Scoreboard Checking | Refer to simulation log |
| Functional Coverage | 100% |

<p align="center">
  <img src="https://img.shields.io/badge/Functional_Coverage-100%25-brightgreen?style=for-the-badge" />
</p>

**Result:** Achieved 100% functional coverage according to the implemented coverage model.

This indicates that all defined functional coverage goals were reached during simulation. Functional coverage alone does not prove complete functional correctness; scoreboard checking and additional verification are also important.

---

## 🚀 12. Future Enhancements

- Constrained-random stimulus generation.
- SystemVerilog Assertions (SVA).
- Opcode and operand cross coverage.
- Directed corner-case testing.
- RTL code coverage analysis.
- Automated regression testing.
- Multiple UVM test scenarios.
- Parameterized ALU verification.
- Improved verification result reporting.

---

## 📚 13. Key Learning Outcomes

- RTL design using Verilog HDL.
- SystemVerilog verification programming.
- UVM testbench architecture.
- Transaction-based stimulus generation.
- Sequencer and driver communication.
- Monitor-based DUT observation.
- Scoreboard-based functional checking.
- Functional coverage collection.
- QuestaSim simulation and waveform debugging.

---

## 👩‍💻 14. Author

**M.Tech – VLSI Design and Embedded Systems**

**Project Domain:** ASIC Design Verification

**Technical Skills:** Verilog HDL | SystemVerilog | UVM | QuestaSim | Functional Verification

**GitHub Repository:**

[UVM-Based-Functional-Verification-of-a-4-Bit-ALU](https://github.com/Lavanya8223/UVM-Based-Functional-Verification-of-a-4-Bit-ALU)

---

<p align="center">
  <b>Thank you for visiting this repository!</b><br/>
  <i>Exploring RTL Design and Functional Verification.</i>
</p>
