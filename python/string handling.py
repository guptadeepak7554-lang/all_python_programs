name="python"
print(name[0])
print(name[2])
print(name[-4])

#string slicing
text="programing"
print(text[0:-4])
print(text[1:4])
print(text[7:])

#string concatenation and repition
s1="hello"
s2="world"
print(s1+" "+s2)
print(s1*3)

#string length

msg="programing"

print(len(msg))

#sttring case method

text="hello"

print(text.upper())
print(text.lower())
print(text.title())
print(text.capitalize())

#search and replace
sentence="python is awesome"
print(sentence.find("i"))
print(sentence.find("s"))
print(sentence.replace("awesome","programing"))

#string testing ,method
s="abc1223"
print(s.isalnum())
print(s.isalpha())
print(s.isdigit())
print("python".islower())

#SPLIT AND STRIP
data = " hello python "
print(data.strip())

text= "apple,banana,mango"

print(text.split(","))

#join
words =[ "i,love,python"]
print("" .join(words))
 
 # looping through string
for char in "Hello":
   print(char)
 
 
