# Implementação Perceptron

import numpy as np

x = np.array([1,2,3]) # Inputs, X
w = np.array([0.1,0.2,0.3]) # Pesos, W
b = 0 # Bias

b = -0.8
z = np.dot(w,x)

print(z)

# Função de ativação

def step(z):
    return 1 if z >= 0 else 0

y = step(z)
print(f"Step Function y: {y}") 

