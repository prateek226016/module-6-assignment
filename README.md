# module-6-assignment
# task 1
assignment 5
students={'prateek':50,'ankit':60,'aniket':70,'money':80,'rohit':90}
name=input("enter student's name: ")
if name in students:
    print("{}'s marks ".format(name),students[name])
else:
    print("Student not found")

# task 2

list=[1,2,3,4,5,6,7,8,9,10]
print("original list: ",list)
a=list[0:5]
print("extracted first five elements: ",a)
a.reverse()
print("reversed first five elements: ",a)
