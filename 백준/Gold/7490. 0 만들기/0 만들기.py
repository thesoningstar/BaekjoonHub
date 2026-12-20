def blank_spaces(exp,ac,num):
  new_ac = 0
  if len(exp)>1:
    if exp[-2] == "-":
      new_ac = ac + int(exp[-1])
      new_ac -= int(exp[-1])*10+num
    elif exp[-2] == "+":
      new_ac = ac - int(exp[-1])
      new_ac += int(exp[-1])*10+num 
    else:
      new_ac = 1000
  else:
    new_ac = ac*10+num
  return new_ac

def DFS(Expression,num,accumulate,N):
  if num == N+1:
    if accumulate == 0:
      print(Expression)
    return
  DFS(Expression+" "+str(num),num+1,blank_spaces(Expression,accumulate,num),N)
  DFS(Expression+"+"+str(num),num+1,accumulate+num,N)
  DFS(Expression+"-"+str(num),num+1,accumulate-num,N)


  

T = int(input())

while(T):
  N = int(input())
  DFS("1",2,1,N)
  print()
  T-=1

  