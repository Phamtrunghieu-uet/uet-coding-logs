def uses_only(word,avaliable):
  word=word.lower()
  avaliable=avaliable.lower()
  co=True
  for i in word:
    if i not in avaliable:
      co=False
      break
  print(co)
def uses_all(word,required):
  word=word.lower()
  required=required.lower()
  co=True
  for i in required:
    if i not in word:
      co=False
      break
  print(co)
word=input().split()
letters=input().split()
uses_only(word,letters)
uses_all(word,letters)

  