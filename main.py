from simulator_8085 import Intel8085
from programs import load_perceptron_program
from perceptron import train_perceptron

if __name__ == "__main__":

    print("=== AND Gate Truth Table ===")
    test_cases = [(0,0,0), (0,1,0), (1,0,0), (1,1,1)]
    for x1, x2, expected in test_cases:
        cpu = Intel8085()
        cpu.write_memory(0x2000, x1)
        cpu.write_memory(0x2001, x2)
        cpu.write_memory(0x2002, 3)
        cpu.write_memory(0x2003, 3)
        cpu.write_memory(0x2004, 250)
        load_perceptron_program(cpu)
        cpu.run(0x1000)
        output = cpu.read_memory(0x2005)
        status = "✅" if output == expected else "❌"
        print(f"AND({x1},{x2}) = {output} expected {expected} {status}")

    # Train!
    dataset = [(0,0,0), (0,1,0), (1,0,0), (1,1,1)]
    W1, W2, Bias = train_perceptron(dataset)
    print(f"\nFinal learned weights: W1={W1} W2={W2} Bias={Bias}")

    # Verify
    print("\n=== Verifying Learned Weights on 8085 ===")
    for x1, x2, expected in dataset:
        cpu = Intel8085()
        cpu.write_memory(0x2000, x1)
        cpu.write_memory(0x2001, x2)
        cpu.write_memory(0x2002, W1)
        cpu.write_memory(0x2003, W2)
        cpu.write_memory(0x2004, Bias)
        load_perceptron_program(cpu)
        cpu.run(0x1000)
        output = cpu.read_memory(0x2005)
        status = "✅" if output == expected else "❌"
        print(f"AND({x1},{x2}) = {output} {status}")

    print("\n=== Training on OR Gate ===")
    or_dataset = [(0,0,0), (0,1,1), (1,0,1), (1,1,1)]
    W1, W2, Bias = train_perceptron(or_dataset)

    print(f"\nFinal learned weights: W1={W1} W2={W2} Bias={Bias}")

    print("\n=== Verifying OR Gate on 8085 ===")
    for x1, x2, expected in or_dataset:
        cpu = Intel8085()
        cpu.write_memory(0x2000, x1)
        cpu.write_memory(0x2001, x2)
        cpu.write_memory(0x2002, W1)
        cpu.write_memory(0x2003, W2)
        cpu.write_memory(0x2004, Bias)
        load_perceptron_program(cpu)
        cpu.run(0x1000)
        output = cpu.read_memory(0x2005)
        status = "✅" if output == expected else "❌"
        print(f"OR({x1},{x2}) = {output} {status}")

    print("\n=== Training on NAND Gate ===")
    nand_dataset = [(0,0,1), (0,1,1), (1,0,1), (1,1,0)]
    W1, W2, Bias = train_perceptron(nand_dataset)

    print(f"\nFinal learned weights: W1={W1} W2={W2} Bias={Bias}")

    print("\n=== Verifying NAND Gate on 8085 ===")
    for x1, x2, expected in nand_dataset:
        cpu = Intel8085()
        cpu.write_memory(0x2000, x1)
        cpu.write_memory(0x2001, x2)
        cpu.write_memory(0x2002, W1)
        cpu.write_memory(0x2003, W2)
        cpu.write_memory(0x2004, Bias)
        load_perceptron_program(cpu)
        cpu.run(0x1000)
        output = cpu.read_memory(0x2005)
        status = "✅" if output == expected else "❌"
        print(f"NAND({x1},{x2}) = {output} {status}")




