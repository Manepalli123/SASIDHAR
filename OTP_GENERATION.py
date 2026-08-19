def binary_search(numbers, number_to_find, low, high):
    result = []

    if low > high:
        return result

    mid = (low + high) // 2

    if numbers[mid] == number_to_find:

        result.append(mid)

        # Search left side
        result += binary_search(numbers, number_to_find, low, mid - 1)

        # Search right side
        result += binary_search(numbers, number_to_find, mid + 1, high)

    elif numbers[mid] < number_to_find:
        result += binary_search(numbers, number_to_find, mid + 1, high)

    else:
        result += binary_search(numbers, number_to_find, low, mid - 1)

    return result

print("VAMSI SASIDHAR IS A GOOD BOY")
numbers = [1, 4, 6, 9, 11, 15, 15, 15, 15, 15, 17, 21, 34, 34, 56]
number_to_find = 15

result = binary_search(numbers, number_to_find, 0, len(numbers) - 1)

print(result)