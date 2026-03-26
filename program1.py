# Union of two sorted arrays with duplicate elimination

arr1 = [1, 2, 3, 5]
arr2 = [2, 3, 4, 6]

i, j = 0, 0
n1, n2 = len(arr1), len(arr2)

union = []

# Compare elements of both arrays
while i < n1 and j < n2:
    if arr1[i] < arr2[j]:
        if arr1[i] not in union:
            union.append(arr1[i])
        i += 1
    elif arr2[j] < arr1[i]:
        if arr2[j] not in union:
            union.append(arr2[j])
        j += 1
    else:
        if arr1[i] not in union:
            union.append(arr1[i])
        i += 1
        j += 1

# Add remaining elements from arr1
while i < n1:
    if arr1[i] not in union:
        union.append(arr1[i])
    i += 1

# Add remaining elements from arr2
while j < n2:
    if arr2[j] not in union:
        union.append(arr2[j])
    j += 1

# Print result
print("Union of arrays:", union)