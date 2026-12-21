'''
import numpy as np


def loss(w):
    return w ** 2

def gradient(w):
    return 2 * w



w = 10
learning_rate = 0.1
epochs = 20

for i in range(epochs):

    grad = gradient(w)

    w = w - learning_rate * grad

    print("Epoch:", i + 1)
    print("Weight:", w)
    print("Loss:", loss(w))
    print("----------------")

'''

w = 0


learning_rate = 0.1

iterations = 20

for i in range(iterations):

    
    loss = (w - 3) ** 2

    gradient = 2 * (w - 3)

    
    w = w - learning_rate * gradient

    print("Iteration:", i + 1)
    print("Loss:", loss)
    print("Weight:", w)
    print("----------------")