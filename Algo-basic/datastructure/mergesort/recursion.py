array_to_be_sorted   = [2,5,62]

def merge_sort(array):

    if len(array) <= 1:
        return array
    length_of_array = len(array)
    mid_index = length_of_array // 2

    left_array = merge_sort(array[:mid_index])
    right_array = merge_sort(array[mid_index:])

    i = j = 0
    result = []

    while i < len(left_array) and j < len(right_array):
        if left_array[i] <= right_array[j]:
            result.append(left_array[i])
            i +=1
        else:
            result.append(right_array[j])
            j+=1



    result.extend(left_array[i:])
    result.extend(right_array[j:])

    return result

print(merge_sort(array_to_be_sorted))