employees = list()
occurences = dict()

with open("dane/korpo.txt") as file:
  for line in file:
    employees.append( int(line.strip()) )


for employee_id in range( len(employees) ):
  current_id = employee_id + 1
  supervisor_count = 0

  while current_id != 1:
    supervisor_count += 1
    current_id = employees[current_id - 1]

  occurences[supervisor_count] = occurences.get(supervisor_count, 0) + 1

maxKey = 0
maxVal = 0

for key, val in occurences.items():
  if key > maxKey:
    maxKey = key
    maxVal = val

print(maxKey, maxVal)