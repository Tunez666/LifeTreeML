import numpy as np
np.set_printoptions(precision=8, suppress=True)

x = -3
h = 0.0001

test_arr = np.array([-3, -1, 0, 1, 3])
def f(x):
    fx = x ** 2
    return fx


def numerical_derivative(x, h):

    if np.any(h == 0):
        raise ValueError("h не должна быть равной нулю")
    else:
        res_one = f(x)
        print("f(x) = ", res_one)

        fx2 = f(x + h)
        print("f(x + h) = ", fx2)

        res_proiz = (fx2 - res_one) / h
        print("res_proiz = ", res_proiz)

        return res_proiz


res_two = numerical_derivative(x, h)

print("Массив")
res_tochn = 2 * test_arr
res_chisl = numerical_derivative(test_arr, h)

print("Разница")
razn = np.abs(res_tochn - res_chisl)
print(razn)

print("Проверка массива h")

h_values = np.array([0.1, 0.01, 0.001, 0.0001])

res_tochn = 2 * test_arr

for h in h_values:
    res_chisl = numerical_derivative(test_arr, h)

    absol_error = np.abs(res_tochn - res_chisl)

    print("Текущее значение h:", h)
    print("Текущая погрешность:", absol_error)

























