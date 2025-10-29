def fun(a=0, b=1):
 return (a**2 + b**2)

#print( fun(2,a=3) )# error fun() got multiple values for argument 'a'
#print(fun(b=3,2) )#error positional argument follows keyword argument
#print( fun(3,b=2))#output 13
# print( fun(a=4,5) ) SyntaxError: positional argument follows keyword argument
