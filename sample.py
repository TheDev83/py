def square(num):
    return num**2


def Sum_of_digit(num):
        sum=0
        while num>1:
              last_digit=num%10
              sum=sum+last_digit
              num//=10
        return sum

# def sum_of_digit(num):
def is_neon(num):
      if num==Sum_of_digit(square(num)):
                print(True)
      else:
             print(False)
      
User_input=int(input("Enter a Num: "))
is_neon(User_input)