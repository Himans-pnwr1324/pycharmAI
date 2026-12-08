student = {'name':'himanshu', 'rollno': 28, 'age': 22}
print(student)
#print(type(student))
student['age'] = 23
print(student)

######## shallow copy concept
student_copy = student
print(student)

print('\n')
student['name'] = 'jaykrit'
print(student,'\n')   # {'name': 'jaykrit', 'rollno': 28, 'age': 23}
student_copy['name'] = 'ayush'
print(student)   #{'name': 'ayush', 'rollno': 28, 'age': 23}
print(student_copy)   #{'name': 'ayush', 'rollno': 28, 'age': 23} ---> here you havinf to seen the both the variable showing smae output so
# to remove this problem we used the concept of shallow copy


