import math


def main():
  points = []
  file = open("dane/dron.txt")
  print(countSquares(file, points))
  print(findPoints(file, points))


def countSquares(file, points):
  square_counter = 0

  for line in file:
    a, b = line.split()
    a = int(a)
    b = int(b)

    if len(points) != 0:
      a += points[-1][0]
      b += points[-1][1]

    points.append((a, b))

    if a > 0 and b > 0 and a < 5000 and b < 5000:
      square_counter += 1
  
  return(square_counter)


def findPoints(file, points):
  for point1 in points:
    for point2 in points:
      for point3 in points:
        
        if point1 == point2 or point2 == point3 or point1 == point3:
          continue

        if (point1[0] + point2[0]) / 2 == point3[0] \
        and (point1[1] + point2[1]) / 2 == point3[1]:
          return point1, point2, point3

main()