
name=input ("Enter name: ")
print (name)

age=input ("Enter age: ")
a = int(age)
print (a) 

print ("Hello ",name +  ", You will turn " , a + "next year") 



'''
Enter name: kk
kk
Enter age: 30
30
Traceback (most recent call last):
  , line 9, in <module>
    print ("Hello ",name +  ", You will turn " , a+1 + "next year")
                                                 ~~~~^~~~~~~~~~~~~
TypeError: unsupported operand type(s) for +: 'int' and 'str'

'''