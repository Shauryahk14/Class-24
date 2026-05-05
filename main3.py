#finding the frecuenccy of a given value
dictionary1 = {1:12,2:89,3:45,5:89,6:45,7:12}
print(dictionary1)
value = 89
counter = 0
for i in dictionary1:
    if dictionary1[i] == value:
        counter+=1
print("89 is repeated:", counter)