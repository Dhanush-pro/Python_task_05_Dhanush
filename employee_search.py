employees = ["John", "Alice", "David", "Sophia", "Michael"]

search_name = input("Enter employee name to search: ")

found = False

for employee in employees:
    if employee.lower() == search_name.lower():
        found = True
        break

if found:
    print("Record Found")
else:
    print("Record Not Found")