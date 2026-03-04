from assembler import Program

def load_perceptron_program(cpu):
    """
    Perceptron forward pass in 8085 machine code
    Memory map:
    0x2000=X1, 0x2001=X2, 0x2002=W1, 0x2003=W2
    0x2004=Bias, 0x2005=Output
    """
    prog = Program(start=0x1000)

    # STEP 1: X1 * W1
    prog.emit(0x3A, 0x00, 0x20)             # LDA 0x2000 → A = X1
    prog.emit(0x47)                          # MOV B,A    → B = X1
    prog.emit(0x3A, 0x02, 0x20)             # LDA 0x2002 → A = W1
    prog.emit(0x4F)                          # MOV C,A    → C = W1
    prog.emit(0xE6, 0xFF)                   # ANI 0xFF   → refresh Z flag

    jz1_pos = len(prog.bytes)
    prog.emit(0xCA, 0x00, 0x00)             # JZ skip1 (placeholder)
    prog.emit(0x3E, 0x00)                   # MVI A, 0

    loop1 = prog.here()
    prog.emit(0x80)                          # ADD B
    prog.emit(0x0D)                          # DCR C
    prog.emit(0xC2, loop1&0xFF, (loop1>>8)&0xFF)  # JNZ loop1

    skip1 = prog.here()
    prog.bytes[jz1_pos+1] = skip1 & 0xFF
    prog.bytes[jz1_pos+2] = (skip1>>8) & 0xFF

    # STEP 2: Save X1*W1 in D
    prog.emit(0x57)                          # MOV D,A

    # STEP 3: X2 * W2
    prog.emit(0x3A, 0x01, 0x20)             # LDA 0x2001 → A = X2
    prog.emit(0x47)                          # MOV B,A    → B = X2
    prog.emit(0x3A, 0x03, 0x20)             # LDA 0x2003 → A = W2
    prog.emit(0x4F)                          # MOV C,A    → C = W2
    prog.emit(0xE6, 0xFF)                   # ANI 0xFF   → refresh Z flag

    jz2_pos = len(prog.bytes)
    prog.emit(0xCA, 0x00, 0x00)             # JZ skip2 (placeholder)
    prog.emit(0x3E, 0x00)                   # MVI A, 0

    loop2 = prog.here()
    prog.emit(0x80)                          # ADD B
    prog.emit(0x0D)                          # DCR C
    prog.emit(0xC2, loop2&0xFF, (loop2>>8)&0xFF)  # JNZ loop2

    skip2 = prog.here()
    prog.bytes[jz2_pos+1] = skip2 & 0xFF
    prog.bytes[jz2_pos+2] = (skip2>>8) & 0xFF

    # STEP 4: A = X1*W1 + X2*W2
    prog.emit(0x82)                          # ADD D → A = sum

    # STEP 5: Save sum in E, load Bias into B, restore sum, add bias
    prog.emit(0x5F)                          # MOV E,A    → E = sum (save!)
    prog.emit(0x3A, 0x04, 0x20)             # LDA 0x2004 → A = Bias
    prog.emit(0x47)                          # MOV B,A    → B = Bias
    prog.emit(0x7B)                          # MOV A,E    → A = sum (restore!)
    prog.emit(0x80)                          # ADD B      → A = sum + Bias

    # STEP 6: Step function
    jm_pos = len(prog.bytes)
    prog.emit(0xFA, 0x00, 0x00)             # JM out0 (placeholder)

    # Output 1 (positive)
    prog.emit(0x3E, 0x01)                   # MVI A, 1
    prog.emit(0x32, 0x05, 0x20)             # STA 0x2005
    prog.emit(0x76)                          # HLT

    out0 = prog.here()
    prog.bytes[jm_pos+1] = out0 & 0xFF
    prog.bytes[jm_pos+2] = (out0>>8) & 0xFF

    # Output 0 (negative)
    prog.emit(0x3E, 0x00)                   # MVI A, 0
    prog.emit(0x32, 0x05, 0x20)             # STA 0x2005
    prog.emit(0x76)                          # HLT

    prog.load(cpu)