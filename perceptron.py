from simulator_8085 import Intel8085
from programs import load_perceptron_program

def train_perceptron(dataset,epochs=100,lr=1):
    """dataset: list of (x1, x2, expected_output)
       lr: learning rate"""
    W1=0
    W2=0
    Bias=0

    print("=== Training Perceptron on 8085 ===")
    print(f"Initial weights: W1={W1} W2={W2} Bias={Bias}\n")

    for epoch in range(epochs):
        errors=0

        for x1,x2,expected in dataset:
            cpu=Intel8085()
            cpu.write_memory(0x2000,x1)
            cpu.write_memory(0x2001, x2)
            cpu.write_memory(0x2002, W1)
            cpu.write_memory(0x2003, W2)
            cpu.write_memory(0x2004, Bias)

            load_perceptron_program(cpu)
            cpu.run(0x1000)
            output=cpu.read_memory(0x2005)
            error=expected-output

            if error != 0:
                errors += 1
                W1   = W1   + lr * error * x1
                W2   = W2   + lr * error * x2
                Bias = Bias + lr * error

                W1=max(-127,min(127,W1))
                W2=max(-127,min(127,W2))
                Bias=max(-127,min(127,Bias))

        print(f"Epoch {epoch+1:3d} | W1={W1:4d} W2={W2:4d} Bias={Bias:4d} | Errors={errors}")

        if errors == 0:
            print(f"\n Converged after {epoch+1} epochs!")
            break

    return W1,W2,Bias
   
