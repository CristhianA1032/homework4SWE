def reverse_sort_dictionary(data_dict: dict) -> list:

    
    output_list = []
    
   
    for name, data_tuple in data_dict.items():
        phone_number = data_tuple[0]  # Get the phone number (index 0 of the tuple)
        output_list.append((name, phone_number))

    final_sorted_list = sorted(
        output_list, 
        key=lambda item: item[0], 
        reverse=True
    )
    
    return final_sorted_list
