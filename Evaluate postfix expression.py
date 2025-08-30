# Evaluate postfix expression
# https://www.geeksforgeeks.org/problems/evaluation-of-postfix-expression1735/1



def evaluate_postfix(arr):
    stack = []

    for token in arr:
        if token not in ["+", "-", "*", "/"]:
            stack.append(int(token))
        else:
            b = stack.pop()
            a = stack.pop()

            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            elif token == "/":
                stack.append(int(a / b))

    return stack[0]


if __name__ == "__main__":
    n = int(input("Enter number of elements: "))
    arr = []

    print("Enter the elements of the postfix expression:")
    for _ in range(n):
        arr.append(input().strip())

    result = evaluate_postfix(arr)
    print("Result:", result)
