arr=[]
print("enter 10 number")
for i in range(10):
    num=int(input(f"enter number{i+1}:"))
    arr.append(num)

maximum=arr[0]
for i in range(1,10):
    if arr[i]>maximum:
       maximum=arr[i]

print("max num is ",maximum)
