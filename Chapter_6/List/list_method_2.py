# 1) Append

#  By default it add the element at the end of the list

A=[1,2,3,4]
print(A)
A.append(8)
print(A)

Name=["Ajmal","khan","lahori"]
print(Name)
Name.append("Jalil khan")
print(Name)

# 2) Extend 

# To insert the element of the list into another as

list_A=[1,2,3,4]
list_B=[3,4,5,6]
list_A.extend(list_B)
print(list_A)

# 3) Insert 
# It is used to store the element in specified location

a=[2,3,4,5]
a.insert(2,"Hi coder _ ")
print(a)

a=['a','n','m']
a.insert(0,"Welcome to learn everything")
print(a)

# 4) Remove 
 # To mention the element in the argument which you want to remove

Name=["Ajmal","Rashid","khan"]
print(Name)
Name.remove("khan")
print(Name)

marks=[2,3,4]
# at a time you can delete just one element
marks.remove(3) 
print(marks)

# 5) Pop 
# Pop is also used to remove the element from list but just required to mention the index number

pop=[2,3,4,5]
pop.pop(0)
print(pop)

# 6) Clear

# it is used to clear the list
a=[3,4,5,6,7]
a.clear()
print(a)

a=["Ali","javid","khanzada"]
a.clear()
print(a)

# 7) Index :
#  it is used to get back the index number of the element

a=[2,3,45,90,87]
index=a.index(2)
print(index)

#  8) count :
# To count the element which exist in the data that how many it occur in the data

a=[2,3,4,4,2,4,5,6,7,7,88,8,88,8,"Ajmal","java","python"]
print(a)
count=a.count(4)
print(count)

# 9) sort :

# It is used to sort the element in the data

a=[2,3,4,5,1,9,5,4,10,-1,6]
a.sort()
print(a)

# 10) Reverse:
# it reverse the data
# opposite of sort

a = [1,2,3,4]
a.reverse()
print(a)

# 11) Min / Max:
list1 = [2,3,4,5,6]
result1 = min(list1)
print(result1)

list2 = [2,3,4,5,6]
result = min(list2)
print(result)

# max

list1 = [2,3,4,5,6]
result1 = max(list1)
print(result1)

list2 = [2,3,4,5,6]
result = max(list2)
print(result)

# To find out the common element in the list

lis = [1,2,3,4,5]
lisB = [2,4,7,8,]
sa = set(lis)
sb = set(lisB)
result=sa.intersection(sb)
print(result)

# to get all

lis = [1,2,3,4,5]
lisB = [2,4,7,8,]
sa = set(lis)
sb = set(lisB)
result=sa.union(sb)
print(result)

# Nested list
# list within list

a=[1,2,3]
b=[4,5,[6,7,8],a]
print("The result of the nested list=",b)


# Create the list using range function

number=range(1,20,2)
print(number)
number2=list(range(1,20,2))
print(number2)

# comprehensive 
# To take the square of the list

square=[]
for i in range(1,20):
    square.append(i**2)
    print(square)

'''
    [1]
[1, 4]
[1, 4, 9]
[1, 4, 9, 16]
[1, 4, 9, 16, 25]
[1, 4, 9, 16, 25, 36]
[1, 4, 9, 16, 25, 36, 49]
[1, 4, 9, 16, 25, 36, 49, 64]
[1, 4, 9, 16, 25, 36, 49, 64, 81]
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121]
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144]
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169]
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196]
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225]
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256]
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289]
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289, 324]
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289, 324, 361]

    '''