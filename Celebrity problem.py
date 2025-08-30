# Celebrity problem
# https://www.geeksforgeeks.org/problems/the-celebrity-problem/1



def findCelebrity(mat):
    n = len(mat)
    a = 0
    b = n - 1

    while a < b:
        if mat[a][b] == 1:
            a += 1  
        else:
            b -= 1  

    candidate = a

    for i in range(n):
        if i != candidate:
            if mat[candidate][i] == 1 or mat[i][candidate] == 0:
                return -1

    return candidate

if __name__ == "__main__":
    mat = [[1, 1, 0],
           [0, 1, 0],
           [0, 1, 1]]
    print("Celebrity:", findCelebrity(mat))  

    mat = [[1, 1],
           [1, 1]]
    print("Celebrity:", findCelebrity(mat))  

    mat = [[1]]
    print("Celebrity:", findCelebrity(mat))  
