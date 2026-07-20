# k=10
# while k<20:
#     print('hii')
#     k+=1


username='snigdha'
password=12345
attempts=0
while attempts<3:
    input_username=input("enter username:")
    input_password=input("enter password:")
    print("logged in successfully")
    break
else:
    print("invalid credentials")
    attempts=attempts+1
    if attempts==3:
      print("account locked ,too many wrong attempts")


         