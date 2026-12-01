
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
print(counts.most_common(3)[0][0])
print(counts.most_common(3)[1][0])
print(counts.most_common(3)[2][0])
tot = int(counts.most_common(3)[0][0]) * int(counts.most_common(3)[1][0]) * int(counts.most_common(3)[2][0])
print(tot)
  
    

