mc = [[-1 for n in range(50)] for m in range(50)]

def dynamicprograming(c,i,j):
    if (i==j):
        return 0
    if (mc[j][j] != -1):
        return mc[i][j]
    mc[i][j] = 999999
    for k in range(i,j):
        mc[i][j] = min(mc[i][j],dynamicprograming(c,i,k) + dynamicprograming(c,k+1,j) + c[i-1]*c[k]*c[j])
    return mc[i][j]

def matrix(c,n):
    i = 1
    j = n-1
    return dynamicprograming(c,i,j)

arr = [5, 10, 15, 20, 25] 
n = len(arr) 
print("Minimum number of multiplications is: ") 
print(matrix(arr, n))