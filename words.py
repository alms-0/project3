import numpy as np
data = np.loadtxt("loop4.csv", delimiter=",", dtype=str, encoding = 'utf8')

def num_letters( num_rows,num_cols):
     return (num_rows + num_cols) * 2 - 4
    
assert num_letters(3, 4) == 10  #3 is the num_rows and 4 is the num_columns
print("Checking assertions.")

rows, columns = data.shape
ls = []


c = 0
while c < columns - 1:
    ls.append(str(data[0, c]) + str(data[0, c + 1]))
    c += 1

r = 0
while r < rows - 1:
    ls.append(str(data[r, columns - 1]) + str(data[r + 1, columns - 1]))
    r += 1

c = columns - 1
while c > 0:
    ls.append(str(data[rows - 1, c]) + str(data[rows - 1, c - 1]))
    c -= 1

r = rows - 1
while r > 0:
    ls.append(str(data[r, 0]) + str(data[r - 1, 0]))
    r -= 1

print(ls)
assert len(ls) == num_letters(rows, columns) 
 

  #this should not throw an error. If it does, most likely your main code is not getting the correct number of letters
