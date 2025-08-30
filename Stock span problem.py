# Stock span problem
# https://www.geeksforgeeks.org/problems/stock-span-problem-1587115621/1



def calculate_stock_span(prices):
    n = len(prices)
    span = [0] * n 
    stack = []     

    span[0] = 1
    stack.append(0)

    for i in range(1, n):
        while stack and prices[stack[-1]] <= prices[i]:
            stack.pop()

        span[i] = i + 1 if not stack else i - stack[-1]

        stack.append(i)

    return span


arr1 = [100, 80, 60, 70, 60, 75, 85]
print("Input:", arr1)
print("Output:", calculate_stock_span(arr1))

arr2 = [10, 4, 5, 90, 120, 80]
print("\nInput:", arr2)
print("Output:", calculate_stock_span(arr2))
