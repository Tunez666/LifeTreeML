import numpy as np

inputs = np.array([1, 1, 0, 0])
weights = np.array([0.2, 0.3, 0.1, 0.4])

bias = -0.5
target = 1

h = 0.0001
learning_rate = 0.1
epochs = 100

def neuron(inputs, weights, bias):
    if inputs.ndim == 1 and weights.ndim == 1:
        if inputs.size == weights.size:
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
    sigmoid = sigmoid_activation(vz_sum)
    return sigmoid

def loss_function(inputs, weights, bias, target):
    pred = predict(inputs, weights, bias)
    loss = mse_loss(target, pred)
    return loss

def weights_gradient(inputs, weights, bias, target, h):
    st_loss = loss_function(inputs, weights, bias, target)
    gradient = np.zeros_like(weights)

    for i in range(weights.size):
        temp_weights = weights.copy()
        temp_weights[i] = temp_weights[i] + h
        new_loss = loss_function(inputs, temp_weights, bias, target)
        gradient[i] = (new_loss - st_loss) / h
    return  gradient


def bias_gradient(inputs, weights, bias, target, h):
    st_loss = loss_function(inputs, weights, bias, target)

    new_bias = bias + h
    new_loss = loss_function(inputs, weights, new_bias, target)
    gradient = (new_loss - st_loss) / h
    return gradient

def gradient_descent(weights, bias, w_gradient, b_gradient, learning_rate):

    new_weights = weights - learning_rate * w_gradient
    print("New weights = ", new_weights)
    new_bias = bias - learning_rate * b_gradient
    print("New bias = ", new_bias)
    new_pred = predict(inputs, new_weights, new_bias)
    print("New pred = ", new_pred)
    new_loss = loss_function(inputs, new_weights, new_bias, target)
    print("New loss = ", new_loss)
    return new_weights, new_bias

for epoch in range(epochs):
    w_grad = weights_gradient(inputs, weights, bias, target, h)
    b_grad = bias_gradient(inputs, weights, bias, target, h)
    print("Iteration = ", epoch)
    weights, bias = gradient_descent(weights, bias, w_grad, b_grad, learning_rate)
    print(" ")
    print(" ")