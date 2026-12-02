def kiem(x):
  if x<2:
    print("False")
  else:
    for i in range(2,x):
      if x%i==0:
        print("False")
        break
    else:
      print(True)
x=int(input())
kiem(x)
             