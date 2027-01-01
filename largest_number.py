arr=[]
num=int(input("Enter no of elements:"))
for i in range (0,num):
    n=int(input("Number:"))
    arr.append(n)
print(arr)
largest_no=arr[0]
for i in  arr:
    if i>largest_no:
        largest_no=i
print("Largest_No:", largest_no)