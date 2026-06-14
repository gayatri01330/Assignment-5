student = {"gayatri":99, "yash":98, "tanu":97, "avi":88, "swara":95}

name= input("enter student's name")
if name in student:
    print(f"{name}: {student[name]}")
else:
    print(f"{name} does not exist in dictionary")
