def employee_city(df):
    return df.groupby("City")["Name"].count()

def max_(df):
    city_count = df.groupby("City")["Name"].count()
    return city_count.idxmax(),city_count.max()

def  avg_salary(df):
    return df.groupby("City")["Salary"].mean()

def atendance(df):
    return df.groupby("City")["Attendance"].mean()