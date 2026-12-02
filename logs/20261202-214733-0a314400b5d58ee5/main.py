def khoang_cach(a,b):
  dem=0
  while x>o or y>0:
    if x%2!=y%2:
      dem=dem+1
    x=x//2
    y=y//2
  print(dem)
a,b=map(int,input().split())
khoang_cach(a,b)
  