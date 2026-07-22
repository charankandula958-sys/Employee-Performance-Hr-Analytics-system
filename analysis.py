def total_Employees(df):
    return df["Name"].count()

def total_departments(df):

    return df["Department"].unique()

def highest_salary(df):

    return df["Salary"].max()
def lowest_salary(df):
    return df["Salary"].min()
def average_salary(df):
    return df["Salary"].mean()
def average_attendance(df):
    return df["Attendance"].mean()

def younest(df):
    return df["Age"].min()
def older(df):
    return df["Age"].max()
