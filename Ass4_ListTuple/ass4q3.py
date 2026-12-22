# list & tuple

lst= [10,20,30]
tpl= (10,20,30)

lst[0]=100
tpl[0]=100          # as tuple will not be assigned values


'''
Traceback (most recent call last):
  line 6, in <module>
    tpl[0]=100
    ~~~^^^
TypeError: 'tuple' object does not support item assignment


'''