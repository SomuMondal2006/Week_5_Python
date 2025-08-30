# Balanced parentheses check
# https://www.hackerrank.com/challenges/balanced-brackets/problem



def isBalanced(s):
    stack = []
    bracket_map = {')': '(', '}': '{', ']': '['}

    for char in s:
        if char in "({[":
            stack.append(char)
        else:
            if not stack or stack[-1] != bracket_map[char]:
                return "NO"
            stack.pop()

    return "YES" if not stack else "NO"


inputs = [
    "{[()]}",       
    "{[(])}",       
    "{{[[(())]]}}"  
]

for s in inputs:
    print(isBalanced(s))
