def selection_sort(salaries):
    n = len(salaries)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if salaries[j] < salaries[min_index]:
                min_index = j
    
        salaries[i], salaries[min_index] = salaries[min_index], salaries[i]
    return salaries

def bubble_sort(salaries):
    n = len(salaries)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if salaries[j] > salaries[j + 1]:
                
                salaries[j], salaries[j + 1] = salaries[j + 1], salaries[j]
    return salaries

print("Enter the number of employees:")
n = int(input())

salaries = []
print("Enter the salaries of employees:")

for i in range(n):
    salary = float(input(f"Salary of employee {i + 1}: "))
    salaries.append(salary)

print("\nOriginal Salaries:")
print(salaries)

sel_sorted = selection_sort(salaries.copy())
print("\nSalaries after Selection Sort (Ascending):")
print(sel_sorted)

bub_sorted = bubble_sort(salaries.copy())
print("\nSalaries after Bubble Sort (Ascending):")
print(bub_sorted)
