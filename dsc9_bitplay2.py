a=int(input("Enter a number"))
b=int(input("Enter a number"))
if (a^b):
    print("Not equal")
else:
    print("Equal")
def oddoccur(array):
    hyu=0
    for element in array:
        hyu=hyu^element
    return hyu
def alloddoccur(array):
    nums={}
    for element in array:
        nums[element]=nums.get(element,0)+1
    for element,count in nums.items():
        if count%2 !=0:
            print(f"{element} is coming {count} times")

ar=int(input("Enter array size"))
arr=[]
while ar>0:
    arr.append(int(input("enter number to be appended")))
    ar=ar-1
print(oddoccur(arr))
alloddoccur(arr)