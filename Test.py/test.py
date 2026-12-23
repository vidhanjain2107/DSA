#Section 1 
n=int(input())

if n>0:
    print("positive")
elif n<0:
    print("negative")
elif n==0:
    print("zero")

if n%2==0:
    print("even")
else:
    print("odd")

if n%3==0 and n%5==0:
    print("it is divisible by both 3 and 5.")

for i in range(n):
    print(n)
total=sum(n)
print(total)
count=0
for number in n:
    if number[n]>10:
        count+=1

for i in range(len(n)-1,0,-1):
    print(i)

n=int(input())
i=len(n)-1
while i>=0:
    print(n[i])
    i-=1

#section 2 

n=int(input())
n.append(70)
for number in n:
    if number==20:
        n.remove(number)
    break


n=int(input())
result_1=max(n)
result_2=min(n)
print(result_1)
print(result_2)
print(len(n))

for i in n(1,5):
    print(i)

nums=int(input())
print(nums[::-1])

nums=int(input())
Largest=float('-inf')
Second_largest=float('-inf')

for num in nums:
    if num>Largest:
        Second_largest=Largest
        largest=num
    elif num>Second_largest and num!=largest:
        Second_largest=num
    print(Second_largest)

n=int(input())
nums=list(map(int,input().split()))
new_nums=[ num*num for num in nums  if num%2==0]
print(new_nums)

#section 3 
text = "Python Programming"
print(text.lower())

text="python Programming"
vovel_count=0
vowels="aeiouAEIOU"
for char in text:
    if char==vowels:
      vovel_count+=1
print(vovel_count)

text="python Programming"
space1=0
spaces = " "
for space in text:
    if space==spaces:
        space1+=1
print(space1)

text="python programming"
print(text[::-1])

text="python Programming"
no_spaces=text.replace(" ","")
total_char=len(no_spaces)

def is_palindrome_slicing(text):
    return text==text[::-1]
print(is_palindrome_slicing("madam"))


def is_palindrome_loop(text):
    left = 0
    right = len(text) - 1
    
    while left < right:
      
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
        
    return True


print(is_palindrome_loop("madam"))  
print(is_palindrome_loop("hello")) 

#section 4
nums=list(map(int,input().split()))
new_dict={}

for num in nums:
    if num in new_dict:
        new_dict[num]+=1
    else:
        new_dict[num]=1
print(new_dict)


num1=set(map(int,input().split()))
num2=set(map(int,input().split()))
for num in num1:
    if num in num2:
        print(num)


num1=set(map(int,input().split()))
num2=set(map(int,input().split()))
for num in num1:
    if num not in num2:
        print(num)
for num in num2:
    if num not in num1:
        print(num)


num1=set(map(int,input().split()))
num2=set(map(int,input().split()))
for num in num1:
    if num not in num2:
        print(num)
for num in num2:
    if num not in num1:
        print(num)

students = [
    ("Amit", 85),
    ("Rahul", 92),
    ("Neha", 78)
]
for name,marks in students:
    print(name,marks)

students = [
    ("Amit", 85),
    ("Rahul", 92),
    ("Neha", 78)
]

all_marks=[]
for name,marks in students:
    all_marks.max(marks)
    print(max(all_marks))

