def factroial(x):
    '''this is a recursivee function to the the factorial of an intiger'''
    
    if x==0 or x==1:
     return 1
    else:
    #calling function inside a function.
     return x* factroial(x-1)

print(factroial.__doc__)
print("the factorial of 0",factroial(0))
print("the factorial of 1",factroial(1))
print("the factorial of 2",factroial(2))
print("the factorial of 5",factroial(5))
print("the factorial of 10",factroial(10))