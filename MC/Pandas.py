# import pandas as pd
# s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
# # print(s)
# # t = pd.Series(["40kg","60kg","45ks"])
# # data = {
# #     'Name': ['Alice', 'Bob', 'Charlie'],
# #     'Age': [25, 30, 35],
# #     'Weight': t
# # }
# #
# # df = pd.DataFrame(data)
# # df['NewCol'] = df['Age'] * 2
#
# testCSV = pd.read_csv('student.csv',header=0)
# testCSV["Weight"] = testCSV["Weight"].astype(str) + "kg"
# print(testCSV)
# # testCSV=testCSV.drop("Age",axis=1)
# # print(testCSV.loc[(testCSV["Weight"] > 32) & (testCSV["Age"] >20)])
# # print(testCSV.loc[2])
#
# testCSV.to_csv(r"E:\Python\output.csv", index=False)
# # df = pd.DataFrame({
# #     'Name': ['Hieu', 'Huy', 'Amj'],
# #     'Age': [10, 20, 30]
# # })
# #
# # df.set_index('Name', inplace=True)
# #
# # print(df.loc['Hieu'])    # ✅ Được
# # # print(df.iloc[0])        # ✅ Được
# # # print(df.loc[0])         # ❌ Lỗi vì index không còn là số 0 nữa
#
# fake = Faker('vi_VN')  # Ngôn ngữ tiếng Việt
#
# students = []
#
# for i in range(1, 101):  # 100 học sinh
#     student = {
#         'Id': i,
#         'Name': fake.name(),
#         'Age': random.randint(15, 18),
#         'Class': f"10A{random.randint(1, 5)}",
#         'Gender': random.choice(['Male', 'Female']),
#         'Math': round(random.uniform(0, 10), 1),
#         'English': round(random.uniform(0, 10), 1),
#         'Chemistry': round(random.uniform(0, 10), 1)
#     }
#     students.append(student)
# df = pd.DataFrame(students)
# df.to_csv(r'E:\Python\Test.csv',index=False)
# print(df)