file = open("dane/korpo.txt")
line_count = len( list(file) )
file.seek(0)

employees = list()
for i in range(line_count + 1):
  employees.append(i)

for line in file:
  employee_id = int(line)
  if employee_id in employees:
    employees.remove(employee_id)

file.close()
print( len(employees) )