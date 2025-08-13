# Owen Fissel
# Eng 103
# matrix_mult.py

def dot_prod(a,b):
    '''
    compute the dotty p of two vectors, must be same length
    '''
    if len(a) !=len(b):
        print('Vectors must be same legth')
        return None
    
    result = 0
    for i in range(len(a)):
        result += a[i] * b[i]  # multiplies elements and adds em
    return result

def matrix_mult(A,B):
    '''
    multiply 2 2d matrices, return the resuling matrix

    '''
    rows_A = len(A)
    cols_A = len(A[0])
    rows_B = len(B)
    cols_B = len(B[0])
    
    if cols_A != rows_B:  # is mult possible?
        return None
    
    result = [] #storage
    
    for i in range(rows_A): #a looper
        row_result = [] 
        
        for j in range(cols_B): #b looper
            col_B = []
            for k in range(rows_B):
                col_B.append(B[k][j])
            dp = dot_prod(A[i], col_B) #dotty p
            row_result.append(dp)
        result.append(row_result)  # puts em in storage
    
    return result
                
