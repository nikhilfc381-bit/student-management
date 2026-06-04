# print("hello world")
# import math 
# a = 4
# [lambda x : x**2 for x in range(0,2,12)]
# for s in range(2,12,3):
#     print(s*s)
# list1 = [123,23,76,22,44,11]
# aq = 12
# import math 
# aq1 = math.factorial(5)
# print(aq1)
# u=12
# while(u<31):
#     print(u*2212)
# temp = 30
# if temp>35:
#     print("hot day")
# elif temp>20:
#     print("pleasent day")
# else:
# #     print("good day")
# a=25
# try:
#     if a>5:
#         if a<20:
#             print("hgh")
# except ValueError:
#     print("invalid")
# a=[]

# a.append(print(x**2) for x in range(1,6))
# print(a)
# a=13
# if a%2==1:
#     print("its an odd number")
# else :
#     print("its even")
# a,b=map(int, input("enter two numbers :").split())
# print(a**b)

# name =input("enter your name: ")
# score = int(input("enter your score : "))
# if score >=90 and score<=100:
#     print(f"{score}: you've got A grade \n excellent")
# elif score<90 and score>=75:
#     print(f"{score}: you've got B grade \n Very Good")
# elif score<75 and score>=60:
#     print(f"{score}: you've got C grade \n Good ")
# elif score>=45 and score <60:
#     print(f"{score}: you've got D grade \n Average")
# else :
#     print(f"{score}:heheheheheheheheheheheheheheheheeheheheheheheheeheheheheheh you've got F grade \n Fail")

#wap to manage course enrollement for students the progra to should allow the adminstrator to enter
#to enter name &corrosponding credit values the program i nclude asy

# WAP to write multiplication table into a file

# num = int(input("Enter a number: "))
# file = open("multiplication.txt", "w")

# for i in range(1, 11):
#     result = num * i
#     file.write(f"{num} x {i} = {result}\n")

# file.close()

# print("Multiplication table written into multiplication.txt")

# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt

# # --- 1. LOAD THE DATA ---
# try:
#     df = pd.read_csv('student_marks.csv')
# except FileNotFoundError:
#     print("Error: 'student_marks.csv' not found.")
#     exit()

# # --- 2. DATA ANALYSIS (PANDAS & NUMPY) ---
# stats = df['Marks'].describe()
# median_marks = np.median(df['Marks'].values)
# pass_count = np.sum(df['Marks'].values >= 35)

# print("--- Statistical Summary ---")
# print(f"Average Marks   : {stats['mean']:.2f}")
# print(f"Median Marks    : {median_marks:.2f}")
# print(f"Highest Marks   : {stats['max']:.0f}")
# print(f"Lowest Marks    : {stats['min']:.0f}")
# print(f"Passed Students : {pass_count} out of {len(df)}")

# # --- 3. VISUALIZATION (SINGLE PERFECT CHART) ---
# plt.figure(figsize=(6, 4))
# plt.bar(df['Name'], df['Marks'], color='teal', edgecolor='black', alpha=0.8)
# plt.axhline(y=35, color='red', linestyle='--', label='Pass Mark (35)')

# plt.title('Student Marks Comparison')
# plt.xlabel('Student Name')
# plt.ylabel('Marks Obtained')
# plt.legend()
# plt.tight_layout()
# plt.show()

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("student.csv")

# Statistical Summary
print(df.describe())

# Average marks
avg = np.mean(df["Marks"])
print("Average Marks:", avg)

# Top Performer
top = df.loc[df["Marks"].idxmax(), "Name"]
print("Top Student:", top)

# Bar Chart
plt.bar(df["Name"], df["Marks"])
plt.title("Student Performance")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()