import collections

inputs = []
while True:
    line = input()
    if line != "":
        inputs.append(line)
    else:
        break
waypoints = "roygbv"
total = 0
pos = 0
for i in inputs[0]:
    x = 0
    if waypoints[pos] == i: 
        x = 1
        pos = (pos + 1) % (len(waypoints))
    while waypoints[pos] != i:
        pos = (pos + 1) % (len(waypoints))
        print(pos)
        x+=1
    print("X = ",x)
    total += x
print("total = ",total)