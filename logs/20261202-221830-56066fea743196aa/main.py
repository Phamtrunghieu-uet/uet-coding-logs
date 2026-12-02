def messi(a,b):
  if len(a)!=len(b):
    print("False")
  else:
    co==True
    for i in range(len(a)):
      if a.index(a[i])!=b.index(b[i]):
        co=False
        break
  print(co)
a,b=input().split()
messi(a,b)