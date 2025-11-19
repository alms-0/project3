import numpy as np

def num_letters( num_rows,num_cols):
     return (num_rows + num_cols) * 2 - 4
    
assert num_letters(3, 4) == 10  #3 is the num_rows and 4 is the num_columns
print("Checking assertions.")


ls = []
c = 0
while c < num_cols:
    ls.append(ls[0,c])
    c += 1
r = 0
while r < num_rows:
    ls.append(ls[r,c-1])
    r += 1
