list1 = [1,2,3,4,5]
list2 = ['apple','mango','orange','banana']
list1.extend(list2)
print(list1)
list1.append(6)
print(list1)
list1.insert(0,6)
list2.remove('orange')
print(list1,list2)
list2.clear()
print(list2)
list1.sort()
print(list1)