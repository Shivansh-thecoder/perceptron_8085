# Perceptron on Intel 8085 Simulator

A machine learning project that implements a **Perceptron neural network** where the forward pass (inference) runs entirely on a custom-built **Intel 8085 microprocessor simulator** written in Python. The training loop runs in Python, which updates weights based on the 8085's output.

---

## What This Project Does

Most ML engineers train neural networks using high-level frameworks like PyTorch or TensorFlow. This project goes all the way down to the hardware level — implementing the core neuron computation in **8085 assembly language** on a simulated 1977 microprocessor.

```
Python (Training Loop)          8085 Simulator (Inference)
──────────────────────          ──────────────────────────
Knows correct answers     →     Receives inputs + weights
Calculates error                Computes (X1×W1)+(X2×W2)+Bias
Updates weights           ←     Returns 0 or 1
Repeats until perfect           Uses Sign flag as step function
```

---

## Project Structure

```
perceptron_8085/
│
├── simulator_8085.py   # Intel 8085 CPU simulator
├── assembler.py        # Assembly helper for address management
├── programs.py         # Perceptron forward pass in 8085 machine code
├── perceptron.py       # ML training loop (Perceptron Learning Rule)
└── main.py             # Runs AND, OR, NAND gate training + verification
```

---

## How the Neuron Works

The 8085 implements a single neuron:

```
X1 ──── W1 ────┐
                ├──→ (X1×W1) + (X2×W2) + Bias ──→ Sign Flag ──→ Output (0 or 1)
X2 ──── W2 ────┘
```

- **Multiplication** is done via repeated addition (8085 has no MUL instruction)
- **Step function** is implemented using the 8085 Sign flag
- **Weights** are stored in memory addresses 0x2002–0x2004
- **Output** is stored at memory address 0x2005

---

## Results

The perceptron autonomously learns logic gates:

| Gate | Learned W1 | Learned W2 | Learned Bias | Epochs |
|------|-----------|-----------|-------------|--------|
| AND  | 2         | 1         | -3          | 6      |
| OR   | 1         | 1         | -1          | 4      |
| NAND | -2        | -1        | 2           | 6      |

Notice NAND weights are exactly negated from AND — the perceptron discovered this relationship on its own.

---

## 8085 Memory Map

| Address | Contents       |
|---------|---------------|
| 0x2000  | Input X1      |
| 0x2001  | Input X2      |
| 0x2002  | Weight W1     |
| 0x2003  | Weight W2     |
| 0x2004  | Bias          |
| 0x2005  | Output (0/1)  |
| 0x1000  | Program start |

---

## Instructions Implemented

The simulator supports 15+ real 8085 instructions:

`LDA` `STA` `MVI` `MOV` `ADD` `DCR` `INR` `JMP` `JNZ` `JZ` `JM` `ANI` `HLT`

---

## How to Run

```bash
# Clone the repo
git clone https://github.com/Shivansh-thecoder/perceptron_8085.git
cd perceptron_8085

# Run
python main.py
```

Expected output:
```
=== AND Gate Truth Table ===
AND(0,0) = 0 expected 0 ✅
AND(0,1) = 0 expected 0 ✅
AND(1,0) = 0 expected 0 ✅
AND(1,1) = 1 expected 1 ✅

=== Training Perceptron on 8085 ===
Initial weights: W1=0 W2=0 Bias=0

Epoch   1 | W1=   1 W2=   1 Bias=   0 | Errors=2
...
✅ Converged after 6 epochs!
```

---

## Why This Project is Interesting

- **Most ECE students** simulate the 8085 to learn assembly — this project uses it as a compute engine for AI
- **Most ML students** never look below the framework level — this project implements inference at the register level
- **Edge AI relevance** — mirrors how real TinyML works: train on a powerful machine, deploy weights to a tiny processor for inference
- **From scratch** — no ML libraries, no 8085 libraries, everything built by hand

---

## Skills Demonstrated

- Intel 8085 architecture and instruction set
- Machine code programming and address management
- Perceptron Learning Rule implementation
- Signed 8-bit arithmetic and two's complement
- Bitwise operations and flag manipulation
- Python OOP and modular project structure

---

## Author

**Shivansh** — ECE + ML/AI enthusiast building at the intersection of hardware and intelligence.