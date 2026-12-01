import collections

inputs = []
while True:
    line = input()
    if line != "":
        inputs.append(line)
    else:
        break
    
tot = 0
counts = collections.Counter(inputs)
print(counts)
tot = int(counts.most_common()[:-4:-1][0][0] ) * int(counts.most_common()[:-4:-1][1][0]) * int(counts.most_common()[:-4:-1][2][0])
print(tot)
  
    

