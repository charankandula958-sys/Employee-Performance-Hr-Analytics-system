def from_IT(df):
    return df[df["Department"] =="IT"]

def from_hr(df):
    return df[df["Department"]=="HR"]

def from_finance(df):
    return df[df["Department"] == "Finance"]

def more_80k(df):
    return df[df["Salary"] == 80000]
def attendance_75(df):
    return df[df["Attendance"] < 75]

def promoted_guys(df):
    return df[df["Promotion"] == "Yes"]
def resigined_guys(df):
    return df[df["Resigned"] == "Yes"]

def exper_guys(df):
    return df["Experience"].max()
