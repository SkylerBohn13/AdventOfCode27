import collections

inputs = []
while True:
    line = input()
    if line != "":
        inputs.append(line)
    else:
        break
waypoints = "roygbv"
points = [6,1,2,3,4,5]
temp = list(inputs[0])
total = 0
pos = 0
rempos = 0
while len(temp) > 0:
    pointsshift = points[-(pos% len(points)):] + points[:-(pos% len(points))]
    largest = 0
    for i in range(0,len(temp)):
        print("TEMP ",temp[i])
        if largest < pointsshift[waypoints.index(temp[i])]:
            largest = pointsshift[waypoints.index(temp[i])]
            rempos = i
            
    print("rempos ",rempos," WAYPOINT ",temp[rempos])
    pos = waypoints.index(temp[rempos])
    temp.remove(temp[rempos])
    print("HERE ",temp)
    total += largest
    print("TOTAL IN PLAY ",total)
print("total = ",total)