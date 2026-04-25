'''
Chapter_06 :- List and Tuple

 Now ! we will about LIST 

 To study the list one thing is very important store the data of multiple variable in single var as list
 Student related data is 

 Name ||
 FatherName ||
 Contact_No ||
 Email || 
  
  if u have not  the knowledge of the list so will be declare as declared var for each one

  Properties of List:
   1) Ordered 
   Mean save element in order

   2) Mutable
   Can be change the element

   3) Dynamic
   To update the value if less then increase or increase then less

   4) Heterogenous
   It store the element of different type of data

   How to create the list
   2-ways of list creation

    1) using square bracket
    2) using list constructor

'''

name=input("Enter the name of the student")
fatherName=input("Enter the father name of your")
print(name)
print(fatherName)



nameStd=input("Enter the name of the student")
list_creation=[nameStd]
list_creation=1
while(list_creation<=10):
    print("The record of the student=",nameStd)
    list_creation+=1



students = []

for i in range(10):
    name = input("Enter the name of the student: ")
    students.append(name)

print("Student Records:")
for s in students:
    print(s)

    # Now we will create the list using list parameter

name=list(("Ajmal",90,45.4,False))
print(name)


# Access to list element




Attendence=[1,2,3,4,5,6,7,8,9,10]
print(Attendence)
print("After update")

print(Attendence[0])

print(Attendence[3])

Attendence[0]="Fail"

print(Attendence)
print("After some more Update")
Attendence[5]=True
print(Attendence)

print("To updata multiple value")
print("using slicing")
Attendence[5:10]=12,13,15,17,19
print(Attendence)

'''
Concatenation of the list mean join multiple list

'''
list_1=[1,2,3,4]
list_2=[3,4,5,6]
result=list_1+list_2
print(result)

'''
Repeated 

'''
list=[1,2,34]
print(list*3)

'''
MemberShip and Cloning alias

'''
marks=[1,2,3]
marks_a=marks
print(marks, "Check there is not distinguish", marks_a)

# if we do any update then update will be appear in both

marks_a[0]="Ajmal khan"
print("This is the after update")
print(marks_a)
print(marks)


# if we want update in one place
marks_1=[1,2,3,4,5]
marks_2=marks_1.copy
marks_1[0]=20
print(marks_2)
print(marks_1)