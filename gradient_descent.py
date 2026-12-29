import numpy as np

x = 3.0
h = 0.0001
learning_rate = 0.1
epochs = 20

def f(x):
    fx = x ** 2
    return fx

def numerical_derivative(x, h):

    if np.any(h == 0):
        raise ValueError("h не должна быть равной нулю")
    else:
        res_one = f(x)
        fx2 = f(x + h)
        res_proiz = (fx2 - res_one) / h
        return res_proiz

def analytical_derivative(x):
    return 2 * x

def gradient_descent(x, derivative, learning_rate):
    for epoch in range(epochs):

        print("iteration = ", epoch)
        print("start data: x = ", x, "h = ", h)
        # Вычисляем производную
        proiz = derivative(x)
        # Обновляем x
        x = x - learning_rate * (proiz)
        # Вычисляем новое значение функции
        loss = f(x)
        # Выводим результаты
        print("Old proiz = ", proiz)
        print("x = ", x)
        print("loss = ", loss)
        print(" ")
        print(" ")
    return x
res = gradient_descent(x, analytical_derivative, learning_rate)


















