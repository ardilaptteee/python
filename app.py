import numpy as np

"""arr = np.arange(1, 11, )
print(arr)

arr = np.array([1,2,3,4,5])
print(arr)

arr = np.array([1,2,3,4,5])
print("suma:", np.sum(arr))
print("media:", np.mean(arr))
print("producto:", np.prod(arr))

matriz =np.arange(1, 10).reshape(3, 3)
print("matriz original:\n", matriz)
print("transpuesta:\n", matriz.T)

arr = np.arange(10)
print("elementos del indice 2 al 6:", arr[2:7])"""

arr = np.arange(10)
arr[arr % 2 == 0] = -1
print("arreglo modificado:", arr)