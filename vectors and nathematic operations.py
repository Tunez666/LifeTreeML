import numpy as np

inputs = np.array([4, 2, 7, 3])
weights = np.array([0.2, 0.4, 0.1, 0.5])


#Вот тут не совсем понял суммировать какой именно результат нужно
#Предположил что сложить сумму и произведение обоих массивов

print(np.sum(inputs * weights))
print(np.dot(inputs, weights))

if np.sum(inputs * weights) == np.dot(inputs, weights):
    print("Они одинаковые")
else: print("Они разные")

print("Среднее значени входного вектора")
print(np.mean(inputs))

print("min", np.min(inputs))
print("max", np.max(inputs))

#Проверка вопроса
inputsTest = np.array([4, 2, 7, 3])
weightsTest = np.array([0, 0, 0, 0])
print("Проврека:", np.dot(inputsTest, weightsTest))