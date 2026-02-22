# Digital Logic Gates in Python

# Define logic gate functions
def AND(a, b):
    return a & b

def OR(a, b):
    return a | b

def NOT(a):
    return 1 - a

def NAND(a, b):
    return NOT(AND(a, b))

def NOR(a, b):
    return NOT(OR(a, b))

def XOR(a, b):
    return a ^ b

# Example: implement a circuit
# Circuit: (A AND B) OR (NOT C)

# Inputs (0 = False, 1 = True)
A = 1
B = 0
C = 1

# Logic circuit
output = OR(AND(A, B), NOT(C))

print("Output of the circuit is:", output)