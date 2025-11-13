def linear_search(customer_ids, target_id):
    for i in range(len(customer_ids)):
        if customer_ids[i] == target_id:
            return i  
    return -1  

def binary_search(customer_ids, target_id):
    
    customer_ids.sort()
    low = 0
    high = len(customer_ids) - 1

    while low <= high:
        mid = (low + high) // 2
        if customer_ids[mid] == target_id:
            return mid  
        elif customer_ids[mid] < target_id:
            low = mid + 1
        else:
            high = mid - 1
    return -1 

customer_ids = [1023, 1001, 1056, 1034, 1099, 1010]
print("Customer Account IDs:", customer_ids)

target_id = int(input("Enter the Customer ID to search: "))

lin_result = linear_search(customer_ids, target_id)
if lin_result != -1:
    print(f" Linear Search: Customer ID {target_id} found at position {lin_result}")
else:
    print(f" Linear Search: Customer ID {target_id} not found")

bin_result = binary_search(customer_ids.copy(), target_id)
if bin_result != -1:
    print(f"Binary Search: Customer ID {target_id} found in sorted list at index {bin_result}")
else:
    print(f"Binary Search: Customer ID {target_id} not found in sorted list")
