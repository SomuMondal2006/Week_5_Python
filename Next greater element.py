# Next greater element
# https://www.geeksforgeeks.org/problems/next-larger-element-1587115620/1



def next_greater_element(arr):
    n = len(arr)
    result = [-1] * n 
    stack = []        

    for i in range(n - 1, -1, -1):
        while stack and arr[stack[-1]] <= arr[i]:
            stack.pop()

        if stack:
            result[i] = arr[stack[-1]]

        stack.append(i)

    return result


if __name__ == "__main__":
    arr1 = [1, 3, 2, 4]
    print("Input:", arr1)
    print("Output:", next_greater_element(arr1))

    arr2 = [6, 8, 0, 1, 3]
    print("\nInput:", arr2)
    print("Output:", next_greater_element(arr2))

    arr3 = [1, 2, 3, 5]
    print("\nInput:", arr3)
    print("Output:", next_greater_element(arr3))

    arr4 = [5, 4, 3, 1]
    print("\nInput:", arr4)
    print("Output:", next_greater_element(arr4))
