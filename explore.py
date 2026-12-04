import pandas as pd

df = pd.read_csv("Phishing_Email.csv")

print("عدد الصفوف والأعمدة:", df.shape)
print("\nأسماء الأعمدة:", df.columns.tolist())
print("\nأول 5 صفوف:")
print(df.head())
print("\nتوزيع التصنيفات:")
print(df["Email Type"].value_counts())
print("\nالقيم الفاضية:")
print(df.isnull().sum())