import numpy as np

targets = np.array([1, 0, 0, 1])

predictions = np.array([0.9, 0.2, 0.7, 0.8])

better_predictions = np.array([0.95, 0.05, 0.1, 0.9])

bad_predictions = np.array([0.1, 0.9, 0.8, 0.2])

def mse_loss(targets, predictions):
    if targets.size == predictions.size:
        if targets.shape == predictions.shape:

            mse = (targets - predictions) ** 2
            avr = mse.mean()
            print("mse:", avr)
            return avr
        else:
            raise ValueError("Массивы имеют разные формы")
    else:
        raise ValueError("Массивы не равны")

res_one = mse_loss(targets, predictions)
res_two = mse_loss(targets, better_predictions)
res_three = mse_loss(targets, bad_predictions)

arr_loss = np.array([res_one, res_two, res_three])
print("min: ", np.min(arr_loss))
print("min: ", np.argmin(arr_loss))

print("max: ", np.max(arr_loss))
print("max: ", np.argmax(arr_loss))
'''
true_mse = (res_one + res_two + res_three) / 3
print("full mse", true_mse)

if true_mse >= 0.9:
    print("accept command")
elif true_mse >= 0.5 and true_mse < 0.9:
    print("request confiramtion")
else:
    print("reject command")
    
if res_one > res_two and res_one > res_three:
    print("res_one better prediction = ", res_one)
elif res_two > res_three and res_two > res_one:
    print("res_two better prediction = ", res_two)
elif res_three > res_two and res_three > res_one:
    print("res_three better prediction = ", res_three)
'''