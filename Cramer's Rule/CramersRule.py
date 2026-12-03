#CramersRule.py

"""This program will use crammers rule to solve a 3x3 matrix that was given by the user."""


def det3(m):
    det = m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])


    return det


#Main program

print("This program uses Cramer's Rule to solve a linear system.")
print("Enter each of the 3 linear equations as four intergers seperated by a space.")
print("For example, x - 2y + 3z = 4 should be entered as 1 -2 3 4.\n")

row00, row01, row02, b1 = input("Enter equation 1:").split()
row10, row11, row12, b2 = input("Enter equation 2:").split()
row20, row21, row22, b3 = input("Enter equation 3:").split()


row00 = float(row00)
row01 = float(row01)
row02 = float(row02)

b1 = float(b1)

row10 = float(row10)
row11 = float(row11)
row12 = float(row12)

b2 = float(b2)

row20 = float(row20)
row21 = float(row21)
row22 = float(row22)

b3 = float(b3)


matrix1 = [[row00, row01, row02],
           [row10, row11, row12],
           [row20, row21, row22]]

matrix2 = [b1,
           b2,
           b3]





matrixX = [[b1, row01, row02],
           [b2, row11, row12],
           [b3, row21, row22]]


matrixY = [[row00, b1, row02],
           [row10, b2, row12],
           [row20, b3, row22]]


matrixZ = [[row00, row01, b1],
           [row10, row11, b2],
           [row20, row21, b3]]



detA = det3(matrix1)


if detA == 0:
    print("\nThe system does not have a unique solution because the determinate is 0")
    
else:
    detX = det3(matrixX)
    detY = det3(matrixY)
    detZ = det3(matrixZ)
    
    print(f"\nThe system has a unique solution ({detX / detA}, {detY / detA}, {detZ / detA})")
    
    
    
    
    
    
    
    
    
    
    
    