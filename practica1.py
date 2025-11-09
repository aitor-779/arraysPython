import numpy as np
print("Ejercicio 5")
a = []
num = int(input("Ingresa un numero: "))
while num!=0:
    a.append(num)
    num = int(input("Ingresa un numero: "))

b = np.array(a)
print (b)
print (b.size)
print (b[::-1])
print(np.min(a))
print(np.max(a))
print(np.mean(a))




print("Ejercicio 4")
a = np.arange(1, 101)
print(a[1:100:2])
print(a[::-1])
#tambien sirve print(array[array%2==0])
print(a[19:39:5])
print(a.dtype)




print("Ejercicio 3")
a = np.random.randint(1,10,100)
print(a)
for i in range(0,a.size):
    if a[i] > 5:
        a[i] = 0

print(a)




print("Ejercicio 2")
a = np.array([10, 20, 30, 40, 50], dtype="int64")
b = np.array([10, 20, 30, 40, 50], dtype="float16")
print(a)
print(b)



print ("Ejercicio 1")
a = np.ones(20)
b = np.zeros(5)
c = np.full(20,10)
d = np.full((3,4),5)
e = np.arange(2,1001,2)
f = np.random.randint(1,100,1000)
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)
