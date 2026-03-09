str="i am student."


#returns true if string ens with substring
str.endswith("ent.") #True
print(str.endswith("ent."))
str.endswith("ent") #False
str.endswith("student.") #True
str.startswith("i am") #True



#capitalize first letter of the string
str.capitalize() #I am student.
print(str.capitalize())

#replaces all occurences of old substring with new substring
str.replace("student","teacher") #i am teacher.
print(str.replace("student","teacher"))

#returns 1st index of 1st occurrer
str.find("am") #2
print(str.find("am"))

#count the number of occurences of a substring
str.count("t") #2
print(str.count("am"))