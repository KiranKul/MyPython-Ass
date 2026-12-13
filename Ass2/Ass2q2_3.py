
a=10                    # immutable objects point to same object
b=10

print(id(a))
print(id(b))

a=[10]                  # list are mutable 
b=[10]

print(id(a))            
print(id(b))

# id function returns the memory address(refrence) of object
'''
 value returned by id ()  is 
 same for immutable object 
 but differnet for mutable objects like list

'''
'''
# immutable objects may share memory by pointing  to same object
140704795043376         # same memory address
140704795043376         # same memory address
2077919804544           # different memory address
2077919919872           # different memory address
# As list are immutable , so separate memory is alloacated

'''
