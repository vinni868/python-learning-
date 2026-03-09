str1="this is a string"
str2='this is also a string'
str3='''this is also a string'''
str4="""this is also a string"""
print(str1)
print(str2)
print(str3)
print(str4)
print(str1 + "\t" + str2)
print(len(str1))

#indexing
strn="vinayaka"
ch=strn[5]
print(ch)
print(strn[0])
print(strn[1])
#we can not modify the string as it is immutable
#strn[0]='v' #error


#slicing
strn1="vinayaka"
str[0:5] #vinay
str[5:7] #aka
print(strn1[0:5])
print(strn1[5:7])