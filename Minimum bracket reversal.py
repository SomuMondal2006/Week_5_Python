# Minimum bracket reversal
# https://www.geeksforgeeks.org/problems/count-the-reversals0401/1



def min_reversals_to_balance(s: str) -> int:
    n = len(s)
    
    if n % 2 != 0:
        return -1

    stack = []

    for char in s:
        if char == '{':
            stack.append(char)
        else:
            if stack and stack[-1] == '{':
                stack.pop()
            else:
                stack.append(char)

    open_count = stack.count('{')
    close_count = stack.count('}')
    reversals = (open_count + 1) // 2 + (close_count + 1) // 2
    return reversals


if __name__ == "__main__":
    s = input("Enter the string: ")
    result = min_reversals_to_balance(s)
    print("Minimum reversals required:", result)
