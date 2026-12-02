def so(x):
  uoc=[]
  for i in range(1,x):
    if x%i==0:
      uoc.append(i)
  if x==sum(uoc):
    print("True")
  else:
    print("False")
x=int(input())
so(x)
  