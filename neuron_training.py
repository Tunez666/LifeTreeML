import numpy as np

inputs = np.array([1, 1, 0, 0])
weights = np.array([0.3, 0.3, 0.1, 0.4])

bias = -0.5
target = 1

h = 0.0001
learning_rate = 0.1
epochs = 100

def neuron(inputs, weights, bias):
    if inputs.ndim == 1 and weights.ndim == 1:
        print("Массивы одномерные")
        if inputs.size == weights.size:
            print("Массивы равны")
            scal = np.dot(inputs, weights)
            sum_lisa = scal + bias
            return sum_lisa
        else:
           raise ValueError("Массивы не равны")
    else:
        raise ValueError("Массивы не одномерные")

def sigmoid_activation(z):
    sigm = 1 / (1 + np.exp(-z))
    return sigm

def mse_loss(targets, predictions):

    mse = (targets - predictions) ** 2
    avr = mse.mean()
    return avr

def predict(inputs, weights, bias):
    vz_sum = neuron(inputs, weights, bias)
    print("vz_sum:", vz_sum)
    sigmoid = sigmoid_activation(vz_sum)
    return sigmoid

def loss_function(inputs, weights, bias, target):
    pred = predict(inputs, weights, bias)
    print("pred:", pred)
    loss = mse_loss(target, pred)
    print("mse:", loss)
    return loss

loss_function(inputs, weights, bias, target)

