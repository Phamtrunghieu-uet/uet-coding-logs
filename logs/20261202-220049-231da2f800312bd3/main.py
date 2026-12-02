def index(arr,k):
  co=False
  vi_tri=1
  for i in arr:
    if int(i)==k:
      print(vi_tri)
      co=True
      break
    vi_tri=vi_tri+1
  if co==True:
    print(vi_tri)
  else:
    print(-1)
arr=input().split()
k=int(input())
index(arr,k)
    
  

