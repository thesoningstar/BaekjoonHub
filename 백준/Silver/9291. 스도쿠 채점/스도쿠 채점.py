T =  int(input())
def H_check():
  for i in range(9):
    temp = []
    for j in range(9):
      temp.append(sudoku[j][i])
    if(len(set(temp))!= 9):
      return False
  return True
def W_check():
  for i in range(9):
    temp = set(sudoku[i])
    if len(temp) != 9:
      return False
  return True

def T_check():
  for i in range(9):
    temp = []
    for j in range(3):
      for k in range(3):
        temp.append(sudoku[i//3*3+j][i%3*3 +k])
    if(len(set(temp)) != 9):
      return False

  return True


for i in range(T):
  sudoku = []
  for j in range(9):
    sudoku.append(list(map(int,input().split())))
  if H_check() and W_check() and T_check():
    print("Case %d: CORRECT"%(i+1))
  else:
    print("Case %d: INCORRECT"%(i+1))
  if i != T-1:
    tokk = input()
