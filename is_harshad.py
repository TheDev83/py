def sum(num):
    sum_digit=0
    while num>0:
        sum_digit=sum_digit+(num%10)
        num//=10
    return sum_digit

def is_harshad(num):

    if num%sum(num)==0:
        print(True)
    else:
        print(False)


is_harshad(10)
is_harshad(89)