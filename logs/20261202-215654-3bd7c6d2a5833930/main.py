def ket_qua(x):
  tong=0
  while x>0:
    c=x%10
    tong=tong+c
    x=x//10
  print(tong)
x=int(input())
ket_qua(x)
  