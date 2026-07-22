def employe_count(df):
    return df.groupby("Department")["Employee_ID"].count()

def  employe_salary(df):
    return df.groupby("Department")["Salary"].mean()

def employe_max_salary(df):
    return df.groupby("Department")["Salary"].max()

def employe_min_salary(df):
    return df.groupby("Department")["Salary"].min()

def attendance(df):
    return df.groupby("Department")["Attendance"]

def promotions(df):
    return df.groupby("Department")["Promotion"]
def resignation(df):
    return df.groupby("Department")["Resigned"]