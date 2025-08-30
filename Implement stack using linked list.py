# Implement stack using linked list
# https://www.geeksforgeeks.org/problems/implement-stack-using-linked-list/1



class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class MyStack:
    def __init__(self):
        self.top = None 

    def push(self, x):
        new_node = Node(x)
        new_node.next = self.top  
        self.top = new_node       

    def pop(self):
        if self.top is None:
            return -1
        popped_value = self.top.data
        self.top = self.top.next  
        return popped_value


def main():
    oper = [[1, 2], [1, 3], [2], [1, 4], [2]]
    stack = MyStack()
    result = []

    for query in oper:
        if query[0] == 1:
            stack.push(query[1])
        elif query[0] == 2:
            result.append(stack.pop())

    print(result)


if __name__ == "__main__":
    main()
