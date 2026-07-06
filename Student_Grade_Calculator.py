n=int(input("Enter the no of subjects: "))
total=0
for i in range(1,n+1):
    marks=float(input(f"Enter the {i} marks: "))
    total += marks
average=total//n
if average>=90:
    print(f"Average is {average} \n Grade - A")
elif average<90 and average>=80:
    print(f"Average is {average} \n Grade - B")
elif average<80 and average>=70:
    print(f"Average is {average} \n Grade - C")
elif average<70 and average>=60:
    print(f"Average is {average} \n Grade - D")
elif average<60 and average>=50:
    print(f"Average is {average} \n Grade - E")
else:
    print("FAIL")