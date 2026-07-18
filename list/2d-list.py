mylist = [
    [1,2,3,4,5],
    ['a','b','c','d','e'],
    ['a1','b2','c3','d4','e5']
]
print(mylist)
print(mylist[2][-1])

for items in mylist[2]:
    print(items)
    
for items in mylist:
    for all in items:
        print(all)