def salaryhike(oldSalaryPerMonth,hike):
    Salary_hike = oldSalaryPerMonth + (oldSalaryPerMonth*(hike/100)) 
    new_salary=oldSalaryPerMonth+Salary_hike
    return new_salary
salary=int(input())
hike=int(input())
newsalary=salaryhike(salary,hike)
print(int(newsalary))