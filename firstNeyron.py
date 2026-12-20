import numpy as np

inputs = np.array([4, 2, 7, 3])
weights = np.array([0.2, 0.4, 0.1, 0.5])
bias = 0.5

def neuron(inputs, weights, bias):
    if inputs.ndim == 1 and weights.ndim == 1:
        print("Массивы одномерные")
        if inputs.size == weights.size:
            print("Массивы равны")

            scal = np.dot(inputs, weights)
            print("Скадярное произведение", scal)

            sum_lisa = scal + bias #Тип переменная называется биас) Дошло?
            #Как любимый кпопер) Мне нравится Лиса
            print("Сумма с со смещением", sum_lisa)
            return sum_lisa
        else:
           raise ValueError("Массивы не равны")
    else:
        raise ValueError("Массивы не одномерные")

res = neuron(inputs, weights, bias)