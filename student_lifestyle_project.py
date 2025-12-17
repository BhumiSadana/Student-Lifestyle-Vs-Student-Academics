import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


df=pd.read_csv(r"C:\Users\bhumi\Downloads\student_habits_performance.csv")


df.head()
print(df.describe())
print(df.isnull().sum())
print(df.columns)

df['parental_education_level']=df['parental_education_level'].fillna("Unknown")


sns.scatterplot(data=df,x="sleep_hours",y="exam_score",hue="gender",palette="Set1")

plt.title("Sleep Hours Vs Exam Score")
plt.show()


sns.lineplot(data=df,x="study_hours_per_day",y="exam_score",hue="gender")
plt.title("Study Hours Vs Exam Score")
plt.show()


df["screen_time"]=df["social_media_hours"]+df["netflix_hours"]
print(df['screen_time'])

sns.scatterplot(data=df,x="exam_score",y="screen_time",hue="gender")
plt.title("Screen Time Vs Exam Score")
plt.show()


plt.bar(df['attendance_percentage'],df['exam_score'],width=0.5)
plt.title("Attendance Percentage Vs Exam Score")
plt.show()



sns.heatmap(data=df[['netflix_hours','social_media_hours','exam_score']].corr(),annot=True,cmap="Blues",vmin=0.2)
plt.title("Correlation Heatmap")
plt.show()

