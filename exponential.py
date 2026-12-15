# # code for power 
# def power( x,n):
#     if (n==0):
#         return 1
#     elif(n%2==0):
#         return(power(x,n//2)*power(x,n//2))
#     else:
#           return(x*power(x,n//2)*power(x,n//2))  

# x,n=2,9
# print (power(x,n))

# code for single time (temp)


def power( x,n):
    if (n==0):
        return 1
    elif(n%2==0):
        return(power(x,n//2)*power(x,n//2))
    else:
          return(x*power(x,n//2)*power(x,n//2))  

x,n=2,-9
else:       
print (power(x,n))



    