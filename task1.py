students={'prateek':50,'ankit':60,'aniket':70,'money':80,'rohit':90}
name=input("enter student's name: ")
if name in students:
    print("{}'s marks ".format(name),students[name])
else:
    print("Student not found")

