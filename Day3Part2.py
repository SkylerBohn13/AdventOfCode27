import collections

def getcorners(posx,posy,line,matrix):
    totalsq = 0
    for i in range(posx+1,len(line)):
        if line[i] == '#':
            # print(i," POSY ",posy)
            if (i - posx) > 0 and ((i-posx) + posy) > 0 and ((i-posx) + posy) < len(inputs[0]) and matrix[(i-posx) + posy][i] == '#' and matrix[(i-posx) + posy][posx] == '#':
                totalsq+=1
                # print("FOUND: ",posy,posx," : ",posy,i," : ",i - posy,i," : ",i - posy,posx)
    return totalsq

def getdiag(posx,posy,matrix):
    totalsq = 0
    move1 = 0
    move2 = 0
    for y in range(posy+1,len(matrix)):
        for i in range(posx+1,len(matrix)):
            if matrix[y][i] == '#':
                move1 = i-posx
                move2 = y-posy
                # print(i," y ",y)
                # print(move1," moves ",move2)
                if posy+move1 < len(matrix) and posx-move2 >= 0 and y+move1 < len(matrix) and i-move2 >= 0 and matrix[posy+move1][posx-move2] == '#' and matrix[y+move1][i-move2] == '#':
                    totalsq+=1
                    # print("FOUND: ",posy,posx," : ",posy,i," : ",i - posy,i," : ",i - posy,posx)
    return totalsq

inputs = []
while True:
    line = input()
    if line != "":
        inputs.append(line)
    else:
        break
tot= 0
for i in range(0,len(inputs)):
    for x in range(0,len(inputs[i])):
        if inputs[i][x] == '#':
            # print("FINDING ",i,x)
            tot+=getcorners(x,i,inputs[i],inputs)
            tot+=getdiag(x,i,inputs)
print("TOTAL:", tot)
    

