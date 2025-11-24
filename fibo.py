import unittest

n = int (input("Input:"))

def fibo(n):
    szam = 1
    for i in range(n):
        szam = (n-1) + (n-2)

    print("Return:", szam)

fibo(n)
        

    
