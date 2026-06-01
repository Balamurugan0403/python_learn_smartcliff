def appraisal_increment(amount,rating):
    total=0
    if rating>=1 and rating<=4:
        increment=amount*(10/100)
        total = amount+increment
        return total
    elif rating>4 and rating<=7:
        increment=amount*(25/100)
        total=amount+increment
        return total
    elif rating>7 and rating<=10:
        increment=amount*(30/100)
        total=amount+increment
        return total
    else:
        pass
salary=int(input("Enter the salary")) 
rating=float(input("Enter the appraisal rating"))
if(salary>0 and rating>=1 and rating<=10):
    new_amount=appraisal_increment(salary,rating)
    print(int(new_amount))
else:
    print("Invalid Input")