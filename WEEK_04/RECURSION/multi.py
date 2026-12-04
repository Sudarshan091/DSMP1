# def fact(number):
#     if number==1:
#         return 1

#     else:
#         return number*fact(number-1)
# print(fact(6))
# multiplying two values using loops without the * operation 
def multi(a,b):
    result=0
    for i in range(b):
        result=result+a
        # print(result)
    print(result)
multi(2,9)

