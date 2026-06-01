from datetime import datetime
DOB=input("Enter your date of birth (YYYY-MM-DD):")
birthdate=datetime.strptime(DOB,"%Y-%m-%d")
todaydate=datetime.today()
age=todaydate.year-birthdate.year
if(todaydate.month,todaydate.day)<(birthdate.month,birthdate.day):
    age=age-1
print(f"Your age is: {age} years")