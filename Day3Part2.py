import collections

def getcorners(posx,posy,line,matrix):
    totalsq = 0
    for i in range(posx+1,len(line)):
        if line[i] == '#':
            print(i," POSY ",posy)
            if (i - posx) > 0 and (i - posx) < len(inputs) and ((i-posx) + posy) > 0 and ((i-posx) + posy) < len(inputs[0]) and matrix[(i-posx) + posy][i] == '#' and matrix[(i-posx) + posy][posx] == '#':
                totalsq+=1
                print("FOUND: ",posy,posx," : ",posy,i," : ",i - posy,i," : ",i - posy,posx)
    return totalsq

def getdiag(posx,posy,matrix):
    totalsq = 0
    for i in range(posx+1,len(matrix)):
        for y in range(posy+1,len(matrix)):
            if matrix[y][i] == '#':
                print(i," y ",y)
                if (i - posx) > 0 and (i - posx) < len(inputs) and ((i-posx) + posy) > 0 and ((i-posx) + posy) < len(inputs[0]) and matrix[(i-posx) + posy][i] == '#' and matrix[(i-posx) + posy][posx] == '#':
                    totalsq+=1
                    print("FOUND: ",posy,posx," : ",posy,i," : ",i - posy,i," : ",i - posy,posx)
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
            print("FINDING ",i,x)
            tot+=getcorners(x,i,inputs[i],inputs)
            tot+=getdiag(x,i,inputs)
print("TOTAL:", tot)
    

