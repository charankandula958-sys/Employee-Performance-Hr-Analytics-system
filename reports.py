def It_employees(df):
    df.to_csv("outputs/It_Employees.csv",index = False)

def HR_Employees(df):
    df.to_csv("outputs/HR employees.csv",index = False)

def Fianance_Employees(df):
    df.to_csv("outputs/Finance_employees.csv",index = False)

def Salary_80k(df):
    df.to_csv("outputs/Salary_Above_80000k.csv",index = False )

def Attendance_Below_75(df):
    df.to_csv("outputs/Attendance_Below_75.csv",index = False)

def Promoted_Employees(df):
    df.to_csv("outputs/Promtoed_employees.csv",index = False)

def Resigned_Employees(df):
    df.to_csv("outputs/resigend_Employees.csv", index = False)

def Department_Wise_Count(df):
    df.to_csv("outputs/Department_Wise_Count.csv", header=True)

def Department_average_Salary(df):
    df.to_csv("outputs/Department_wise_Average_Saary.csv")

def Department_Max_Salary(df):
    df.to_csv("outputs/Department_wMax_Salary.csv")

def Department_Min_Salary(df):
    df.to_csv("outputs/Department_Min_Salary.csv")

def City_Employee_Count(df):
    df.to_csv("outputs/City_Employee_Count.csv")

def city_Average_Salary(df):
    df.to_csv("outputs/City_Average_Salary.csv")

def city_Average_Attendance(df):
    df.to_csv("outputs/City_Average_Attendance.csv")

