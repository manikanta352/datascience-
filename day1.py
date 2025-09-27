def FirstFuntion(a,b,ops):
    if(ops=="+"):
        result= a+b
    elif(ops=="-"):
        result= a-b
    elif(ops=="*"):
        result= a*b
    elif(ops=="/"):
        result=a/b
    else:
        print('invalid input')

    return result

    
print(FirstFuntion(a=10,b=3,ops="+"))
    



