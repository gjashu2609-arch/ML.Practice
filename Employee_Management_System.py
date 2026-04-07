def add_employee(employeee):
        print ("enter the details")
        while True:
            emp_id=input("enter emp id :")
            if emp_id not in employeee.keys():
                break
            else :
               print ("entered id already exists please re enter")
        name=input("enter the employee name:")
        age=int(input("enter the age"))
        department=input("enter the department")
        salary=int(input("enter the salary"))
        employeee[emp_id]={"name":name,"age":age,"department":department,"salary":salary}
        print ("added sucessfully")
def view_employee(employeee):
    print("employee details :")
    print(employeee)
def search_employee(emp_id,employeee):
    if emp_id in employeee.keys():
        print (employeee[emp_id])
    else :
        print (" employee not found")

def main():
    employee={}
    while True:
        print ("*****menu*****")
        print ("1.Add Employee")
        print ("2.View All Employees")
        print ("3.Search for Employee")
        print ("4.exit")
        choice=int(input(" enter your choice"))
        match choice:
            case 1:
               add_employee(employee)
            case 2:
                view_employee(employee)
            case 3:
                id=input("enter id to search")
                search_employee(id,employee)
            case 4:
                print(" thank you  !!!")
                break
            case _ :
                print ("re enter a valid choice")
if __name__ == "__main__":
    main()