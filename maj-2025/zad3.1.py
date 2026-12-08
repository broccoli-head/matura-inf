import math

file = open("dane/dron.txt")
counter = 0

for line in file:
  a, b = line.split()
  gcd = math.gcd(abs(int(a)), abs(int(b)))

  if gcd > 1:
    counter += 1

print(counter)