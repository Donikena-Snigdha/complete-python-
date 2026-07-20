# largest number in the list
# Numbers=[1,55,27,90,77,54]
# print(max(Numbers))
# print(min(Numbers))



#second largest number in the list
# number=[10,80,50,30,70,100]
# number.sort()
# print(number[-2])



#remove duplicates from the list
# numbers=[1,3,5,7,5,3,1,3,4,5]
# numbers=list(set(numbers))
# print(numbers)



#even or odd number
#  num=int(input("enter a number:"))
# if num%2==0:
#     print("even")
# else:
#     print("odd")



#greater or smallest number
# a=10
# b=20
# if a<b:
#     print("greater")
# else:
#     print("smallest")
 


# swapping a number without using temp
# a=10
# b=20
# a,b=b,a
# print(a,b)



# swapping numbers using with temp
# a=18
# b=66
# temp=a
# a=b
# b=temp
# print(a,b)



#find the factorial of a number
# num=12
# fact=1
# for i in range(1,num+1):
#     fact=fact*i
#     print(fact)



#check if a number is prime 
# num=5
# if num>1:
#     for i in range(2,num):
#         if num %i==0:
#             print("not prime")
#             break
#         else:
#             print("prime")



#reverse a string
# str="snigdha"
# print(str[::-1])



#reverse number
# num=12345
# print(str(num)[::-1])



#count the number of vowels
# text="according"
# count=0
# for ch in text:
#     if ch in "aeiouAEIOU":
#         count+=1
#         print(count)



#count the number of digits
# num=12345
# count=0
# while num>0:
#     count+=1
#     num=num//10
#     print(count)



#palindrome number
# num=12122121
# if str(num)==str(num)[::-1]:
#     print("palindrome")
# else:
#     print("not palindrome")



#palindrome in srting
# str="madam"
# if str==str[::-1]:
#     print("palindrome")
# else:
#     print("not palindrome")


#fibonacci series
# a=10
# b=20
# for i in range(10):
#     print(a,end=" ")
#     a,b=b,a+b



#armstrong number
# num=153
# sum=0
# for i in str(num):
#     sum=sum+int(i)**3
#     if sum==num:
#         print("armstrong")
#     else:
#         print("not an armstrong")



#sum of digits
# num=57363
# sum=0
# while num>0:
#     digit=num%10
#     sum=sum+digit
#     num=num//10
#     print(sum)



#find length without len()
# text="python"
# count=0
# for i in text:
#     count=count+1
#     print(count)



#check anagram
# a="silent"
# b="listen"
# if sorted(a)==sorted(b):
#     print("palindrome")
# else:
#     print("not palindrome")



#merge two lists
# list1=[2,3,5,6]
# list2=[6,7,3,5]
# list3=list1+list2
# print(list3)



#positive or negative
# num=-6
# if num>0:
#     print("positive")
# else:
#     print("negative")



#leap year
# year=2024
# if year%4==0:
#     print("leap year")
# else:
#     print("not a leap year")

 

#average of numbers
# num=[10,20,30,40,50]
# total=sum(num)
# average=total/len(num)
# print(average)



#divisible by 5
# num=int(input("enter a number:"))
# if num%5==0:
#     print("divisible")
# else:
#     print("not divisible")



# divisible by 3 and 5
# num=15
# if num%3==0 and num%5==0:
#     print("divisible")
# else: 
#     print("not divisible")



#multiplication of 5
# num=5
# for i in range(1,11):
#     print(num,"x",i,"=",num*i)
# num=28
# for i in range(1,11):
#     print(num,"x",i,"=",num*i)



#common elements
# list1=[1,2,3,3,6,7]
# list2=[7,8,9,3,5,1]
# for i in list1:
#     if i in list2:
#         print(i)



#sort a list
# list=[10,80,40,20,70]
# list.sort()
# print(list)



#largest of three numbers
# a=10
# b=12
# c=24
# largest=a
# if b>largest:
#     largest=b
# if c>largest:
#     largest=c
#     print("largest")
#or
# a=10
# b=15
# c=20
# largest=a
# if b>largest:
#     largest=b
# if c>largest:
#     largest=c
#     print(largest)



#print even numbers from 1 to 20
# for i in range(1,21):
#     if i%2==0:
#         print(i)


#print odd numbers from 1 to 20
# for i in range(0,20):
#     if i%2!=0:
#         print(i)



#sum of frst 10 natural numbers
# sum=0
# for i in range(1,11):
#     sum=sum+i
#     print(sum)



#print squares from 1 to 5
# for i in range(1,6):
#     print(i*i)



#check if list is empty
# numbers=[]
# if numbers==[]:
#     print("list is empty")
# else:
#     print("list is not empty")



#covert string to lower case and upper case
# str1="donikena snigdha"
# print(str1.upper())
# str2="DONIKENA SNIGDHA"
# print(str2.lower())



#remove spaces
# var="Hello World"
# var=var.replace("","")
# print(var)



#positive negative and zero 
# num=int(input("enter a number:"))
# if num>0:
#     print("positive")
# elif num<0:
#     print("negative")
# else:
#     print("zero")



#cube of a number
# num=6
# print(num*num*num)



#check starts and ends with
# text1="python"
# if text1.startswith("p"):
#     print("yes")
# else:
#     print("no") 
# text2="python"
# if text2.endswith("n"):
#     print("yes")
# else:
#     print("no")
    



#list to tuple
# list=[2,4,6,8]
# print(tuple(list))




#remove element
# list=[1,2,3,4,55]
# list.remove(55)
# print(list)



#add element
# list=[1,2,3,4]
# list.append(5)
# print(list)



# insert elemnet
# list=[5,6,7,8]
# list.insert(9,10)
# print(list)



# descending order
# numbers=[1,2,7,3,9]
# numbers.sort(reverse=True)
# print(numbers)


# PATTERNS
#straight line
# for i in range(5):
#     for j in range(5):
#         print("*")



#right triangle star pattern
# rows=8
# for i in range(1,rows+1):
#     print("*"*i)


#inverted triangle
# rows=5
# for i in range(rows,0,-1):
#     print("*"*i)


#print square
# rows=5
# for i in range(rows):
#     print("*"*rows)



#print number triangle
# rows=8
# for i in range(1,rows+1):
#     for j in range(1,i+1):
#         print(j,end=" ")
        
#     print()



#same number triangle
# rows=5
# for i in range(1,rows+1):
#     for j in range(i):
#         print(i,end="")
#     print()


#reverse number triangle
# rows=5
# for i in range(5,0,-1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()



#pyramid pattern
# rows=5
# for i in range(rows):
#     for j in range(rows-i-1):
#         print("",end="")
#     for k in range(2*i+1):
#      print("*",end="")
#     print()



#right aligned triangle
# rows=5
# for i in range(1,rows+1):
#     print(""*(rows-i)+""*i)


#floyds triangle
num=1
for i in range(1,6):
    for j in range(i):
        print(num,end="")
        num+=1
    print()