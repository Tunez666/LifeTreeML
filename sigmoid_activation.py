import numpy as np

inputs = np.array([-10, -5, -1, 0, 1, 5, 10])
weights = np.array([0.2, 0.4, 0.1, 0.5, 0.7, 0.4, 0.9])
bias = -0.5
ar = np.array([1, 5, 9.5])

def neuron(inputs, weights, bias):
    if inputs.ndim == 1 and weights.ndim == 1:
        print("Массивы одномерные")
        if inputs.size == weights.size:
            print("Массивы равны")

            scal = np.dot(inputs, weights)
            print("Скалярное произведение", scal)

            sum_lisa = scal + bias
            print("Сумма с со смещением", sum_lisa)
            return sum_lisa
        else:
           raise ValueError("Массивы не равны")
    else:
        raise ValueError("Массивы не одномерные")

z = neuron(inputs, weights, bias)

print("Сигмоидная активация")
def sigmoid_activation(z):
    sigm = 1 / (1 + np.exp(-z))
    print("res ", sigm)
    return sigm

res = sigmoid_activation(z)

res = sigmoid_activation(ar)

print("Сигмоидная активация c массивом")
def sigmoid_activation_arr(ar):
    sigm_arr = 1 / (1 + np.exp(-ar))
    print("res ", sigm_arr)
    return sigm_arr

res_ar = sigmoid_activation_arr(ar)