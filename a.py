#---- School Class Organiser ----

#STEP 1 - Create a list of classmates
classmates = ["Atticus", "Isabel", "Malen", "Maria", "Jannat"]
#         -->    0           1        2        3         4
#         <--    -5          -4      -3        -2        -1
print("Class list:", classmates)

#STEP 2 - Access the list
print("Total students:", len(classmates))
print("First student:", classmates[0])
print("Last student", classmates[-1])
print("First three:", classmates[:3])

# STEP 3 - moddify the list
classmates.append("Meera")
print("\nAfter adding Meera:", classmates)
classmates.extend(["Elliot",'Cryistyn','Avery'])
print("\nAfter adding Multiple elements:", classmates)
classmates.insert(3,"Alice")
print("\nAfter adding ultiple elements:", classmates)

classmates.remove("Jannat")
print("After removing Jannat:", classmates)
classmates.pop()
print("After removing last element:", classmates)




classmates.sort()
print("Sorted alphabetically:", classmates)
classmates.reverse()
print("Reversed:", classmates)

# STEP 4 - Create a teacher dictionary
teacher = {"name": " Mr. Wood","subject": "Math", "experience":5}
print("\nTecher profile:",teacher)

# STEP 5 - Dictionary operations
print("Subject:", teacher["subject"])
print("Experience:", teacher.get("experience", "Not found"))
teacher["experience"] = 6 #modify

teacher["email"] = "sharma@school.com" #added

teacher.pop("experience")

print("Updated teacher profile:", teacher)

# STEP 6 - Convert lists to a student directory

roll_numbers = [1, 2, 3, 4, 5]

names = ["Aarav", "Priya", "Rahul", "Sneha", "Meera"]

student_directory = dict(zip(roll_numbers, names))

print("\nStudent Directory:", student_directory)

print("Student at Roll 3:", student_directory[3])