num1=list(map(int,input().split()))
num2=list(map(int,input().split()))
if len(num1)!=len(num2):
    print(False)
else:
    equal=True

    for i in range(len(num1)):
        if num1[i]!=num2[i]:
            equal=False
            break
    print(equal)