#P07_Paritmetica.py

n = int(input("n= "))
an = int(input("an= "))
d = int(input("d= "))

a1 = an - (n-1) * d
print("a1 = ",a1)
print()

k = n
s = 0
print("n        a          s       \n")

n = 1
while n < k+1:
    a = a1 + (n - 1) * d
    s = a + s
    print(n,"     ",a,"    ",    s)
    #print(s, end = " ")
    n = n + 1
