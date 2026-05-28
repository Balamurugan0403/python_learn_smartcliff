Greet="Welcome" 
print(Greet)
print(len(Greet))
for i in Greet:
    print(i)
print(Greet[:5])
print(Greet[:-1])
print(Greet[-6:-1])
print(Greet[-4:])
print(Greet[::-1])
print(Greet[0:7:2])
print(Greet[-4:-1:-1]) #empty string
print(Greet[::-2])
print(Greet[:6:-2]) #empty string
new_Greet='G'+Greet[1:]  #creating new object and assigning a values
print('G'+Greet[3:])
print('G'+Greet[-4:-1:]) 
print(new_Greet)
text="Hard work never fails it vains"
print("never" in text)
print(dir(text))
print(text.replace("work","karen"))
print(text.upper())
print(text.lower())
print(text.find("never"))
word="banana"
print(word.find("na",2))
print(word.find("na"))
print(word.find("na",4))
print(word.count('n'))
print(word.capitalize())
print(word.isalnum())
print(word.isalpha())
print(word.isnumeric())
print(word.startswith("ban"))
print(word.endswith("na"))
palin="malayalam"
if(palin==palin[::-1]):
    print("palindrome")
print(palin.__eq__(palin))

Stringval="bala123"
digit=0
letter=0
for i in Stringval:
    if i.isdigit():
        digit=digit+1
    elif i.isalpha():
        letter=letter+1
    else:
        pass
print("number:",digit)
print("letter",letter)
del Greet
print(Greet) #name error beacuse we delete the value
