def merge_list(list1: list, list2: list) -> list:

    merged = list1 + list2

    for element in merged:
        if not isinstance(element, int):
            raise TypeError("List elements must all be integers.")
    
    for i in range(1, len(merged)):
        current_value = merged[i]
        
        j = i - 1

        while j>= 0 and current_value < merged[j]:
            merged[j + 1] = merged[j]
            j -= 1
        
        merged[j + 1] = current_value

    return merged