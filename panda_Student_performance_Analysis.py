# Student Performance Analysis using Pandas
# Topics: loc, masks, conditional updates, np.where
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Student_ID": [101, 102, 103, 104, 105],
    "Name": ["Aman", "Riya", "Karan", "Priya", "Neha"],
    "Course": ["Python", "SQL", "Python", "ML", "SQL"],
    "Score": [78, 92, 65, 88, 95],
    "Completed": ["Yes", "Yes", "No", "Yes", "No"]
})

print(df)

df.loc[df["Name"]=="Karan","Completed"]="Yes"
print(df)

df.loc[df["Course"]=="Python","Score"]+=5
print(df)
df["Certificate"]=np.where((df["Score"]>=80)&(df["Completed"]=="Yes"),"Eligible","Not Eligible")
print(df)

df.loc[df["Name"]=="Aman","Score"]=82
print(df)
df.loc[df["Name"]=="Priya","Score"]=91
print(df)
df.loc[df["Name"]=="Neha","Completed"]="Yes"
print(df)
df["Final_Status"]=np.where((df["Score"]>=85)&(df["Completed"]=="Yes"),"Ready for internship","Not ready")
print(df)
df["Performance"]=" "
print(df)
mask1= df["Score"]>= 90
mask2= (df["Score"]>=75)&(df["Score"]<90)
mask3= df["Score"]<75
df.loc[mask1,"Performance"]="Excellent"
df.loc[mask2,"Performance"]="Good"
df.loc[mask3,"Performance"]="Need Improvement"
print(df)
