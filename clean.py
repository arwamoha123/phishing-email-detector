import pandas as pd

df = pd.read_csv("Phishing_Email.csv")

# 1) Remove useless column, empty and duplicate emails
df = df.drop(columns=["Unnamed: 0"])
df = df.dropna(subset=["Email Text"])
before = len(df)
df = df.drop_duplicates(subset=["Email Text"])
print("Duplicates removed:", before - len(df))

# 2) Rename columns and convert labels to numbers
df = df.rename(columns={"Email Text": "text", "Email Type": "label"})
df["label"] = df["label"].map({"Phishing Email": 1, "Safe Email": 0})

# 3) Security features
url_pattern = r"https?://\S+|www\.\S+"
urgent_words = ["urgent", "verify", "suspended", "password", "click",
                "confirm", "limited", "winner", "free", "account"]

df["num_urls"] = df["text"].str.count(url_pattern)
df["has_ip_url"] = df["text"].str.contains(r"https?://\d+\.\d+\.\d+\.\d+", regex=True).astype(int)
df["urgent_count"] = df["text"].str.lower().apply(lambda t: sum(t.count(w) for w in urgent_words))
df["length"] = df["text"].str.len()

# 4) Compare phishing vs safe
print("\nRows after cleaning:", len(df))
print(df["label"].value_counts())
print("\nAverage features (0 = Safe, 1 = Phishing):")
print(df.groupby("label")[["num_urls", "has_ip_url", "urgent_count", "length"]].mean().round(2))

df.to_csv("clean_emails.csv", index=False)
print("\nSaved clean_emails.csv")