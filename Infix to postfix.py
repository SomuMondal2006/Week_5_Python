# Infix to postfix
# https://www.geeksforgeeks.org/problems/infix-to-postfix-1587115620/1



def precedence(op):
    if op == '^':
        return 3
    elif op == '*' or op == '/':
        return 2
    elif op == '+' or op == '-':
        return 1
    else:
        return 0

def infix_to_postfix(expression):
    stack = []  
    result = ""  

    for ch in expression:
        if ch.isalnum():
            result += ch

        elif ch == '(':
            stack.append(ch)

        elif ch == ')':
            while stack and stack[-1] != '(':
                result += stack.pop()
            stack.pop() 

        else:
            while stack and precedence(stack[-1]) >= precedence(ch):
                result += stack.pop()
            stack.append(ch)

    while stack:
        result += stack.pop()

    return result


if __name__ == "__main__":
    n = int(input("Enter number of expressions: ")) 

    for i in range(n):
        expr = input(f"Enter expression {i+1}: ")
        postfix = infix_to_postfix(expr)
        print(f"Postfix expression: {postfix}")
