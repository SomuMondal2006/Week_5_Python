# Implement stack using array
# https://www.geeksforgeeks.org/problems/implement-stack-using-array/1



class MyStack:
    def __init__(self):
        self.stack = [] 

    def push(self, x):
        self.stack.append(x)

    def pop(self):
        if len(self.stack) == 0:
            return -1
        return self.stack.pop()


def main():
    oper = list(map(int, input("Enter space-separated operations: ").split()))
    
    stack = MyStack()
    
    result = []
    
    i = 0
    while i < len(oper):
        if oper[i] == 1:  
            i += 1
            stack.push(oper[i])
        elif oper[i] == 2: 
            result.append(stack.pop())
        i += 1
    
    print("Output:", result)


if __name__ == "__main__":
    main()
