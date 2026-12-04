try:
    def div(a,b):

        return a/b

        # if b==0:
        # print('zero division error occured')
    obj=div(2,0)
    print(obj)
    # print('invalid value of b , zerodivisionerror')

except ZeroDivisionError:

    print('end of code execution')

