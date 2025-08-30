# Hackerrank: Simple text editor
# https://www.hackerrank.com/challenges/simple-text-editor/problem



def simple_text_editor():
    Q = int(input().strip())

    s = ""        
    history = []  
    for _ in range(Q):
        operation = input().strip().split()
        op_type = int(operation[0])

        if op_type == 1: 
            history.append(s)  
            s += operation[1]

        elif op_type == 2:  
            history.append(s)  
            k = int(operation[1])
            s = s[:-k]

        elif op_type == 3:  
            k = int(operation[1])
            print(s[k - 1])

        elif op_type == 4:  
            s = history.pop() if history else s
