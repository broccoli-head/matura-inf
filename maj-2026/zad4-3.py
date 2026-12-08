file = open("dane/korpo.txt")
occurences = dict()

for line in file:
  employee_id = int(line)
  occurences[employee_id] = occurences.get(employee_id, 0) + 1

file.close()

maxKey = 0
maxVal = 0

for key, val in occurences.items():
  if val > maxVal:
    maxKey = key
    maxVal = val
  
print(maxKey, maxVal)