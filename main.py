print("Were gonna calculate the circumfrence of the circle with your inputed dimensions: ")
print("Formula is = 22/7 X Diameter")
Pie = 22
diameter = int(input("ENter the diameter of the circle here"))

def circumfrence():
    radius = diameter/2
    Calcuations =  (2*Pie * radius)/7
    print(Calcuations)
circumfrence()