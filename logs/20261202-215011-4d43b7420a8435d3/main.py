def khoang_cach(x,y):
  dem=0
  while x>0 or y>0:
    if x%2!=y%2:
      dem=dem+1
    x=x//2
    y=y//2
  print(dem)
x,y=map(int,input().split())
khoang_cach(x,y)
  