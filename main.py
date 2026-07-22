import pandas as pd 
import analysis
import Employee_filtering
import city_analysis
import department_analysis
import reports



df = pd.read_csv("Employe_data.csv")



# analysis
highest = analysis.highest_salary(df)
depart = analysis.total_departments(df)
total = analysis.total_Employees(df)
lowest = analysis.lowest_salary(df)
average_salary = analysis.average_salary(df)
average_attendance = analysis.average_attendance(df)
older = analysis.older(df)
youngest = analysis.younest(df)



# deparatment analysis
department_wisw_employee_count = department_analysis.employe_count(df)
department_wise_avg_sal = department_analysis.employe_salary(df)
max_sal = department_analysis.employe_max_salary(df)
minimum_salary = department_analysis.employe_min_salary(df)
attendance_department_wise = department_analysis.attendance(df)
department_wise_pro = department_analysis.promotions(df)
department_wise_resignations = department_analysis.resignation(df)




# city analysis
city_count = city_analysis.employee_city(df)
highest_employe = city_analysis.max_(df)
average_salary = city_analysis.avg_salary(df)
avg_attendace = city_analysis.atendance(df)


## empoye filtering
IT = Employee_filtering.from_IT(df)
hr = Employee_filtering.from_hr(df)
finance = Employee_filtering.from_finance(df)
chill_guys = Employee_filtering.more_80k(df)
bunkers = Employee_filtering.attendance_75(df)
lucky_guys = Employee_filtering.promoted_guys(df)
guys = Employee_filtering.resigined_guys(df)
experin = Employee_filtering.exper_guys(df)


# printing separete files for every response _Data

reports.It_employees(IT)
reports.HR_Employees(hr)
reports.Fianance_Employees(finance)
reports.Salary_80k(chill_guys)
reports.Attendance_Below_75(bunkers)
reports.Promoted_Employees(lucky_guys)
reports.Resigned_Employees(guys)
reports.Department_Wise_Count(department_wisw_employee_count)
reports.Department_average_Salary(department_wise_avg_sal)
reports.Department_Max_Salary(max_sal)
reports.Department_Min_Salary(minimum_salary)
reports.City_Employee_Count(city_count)
reports.city_Average_Salary(average_salary)
reports.city_Average_Attendance(avg_attendace)

print("process completed")