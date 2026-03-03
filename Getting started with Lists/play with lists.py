L = [4,7,8,3,6,9,8,1,2,5]
print("Original List: ",L)

count = 0

for i in L:
    count += i

avg = count / len(L)

print("Sum: ",count)
print("Average: ",avg)

L.sort()
print("Smallest element is: ",L[0])
print("Largest element is: ",L[-1])
