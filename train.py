import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.metrics import classification_report, confusion_matrix

df = pd.read_csv("clean_emails.csv")
df["text"] = df["text"].astype(str)

# Urgent words per 1,000 characters (fairer than a raw count)
df["urgent_density"] = df["urgent_count"] / (df["length"] + 1) * 1000

features = ["text", "num_urls", "has_ip_url", "urgent_density"]
X = df[features]
y = df["label"]

# 80% training, 20% testing, same phishing/safe ratio in both
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

# Text -> TF-IDF, security features -> scaled numbers
preprocess = ColumnTransformer([
    ("tfidf", TfidfVectorizer(stop_words="english", max_features=20000, ngram_range=(1, 2)), "text"),
    ("security", StandardScaler(), ["num_urls", "has_ip_url", "urgent_density"]),
])

models = {
    "Logistic Regression": LogisticRegression(max_iter=1000, class_weight="balanced"),
"Linear SVM": LinearSVC(class_weight="balanced", max_iter=5000),
}

for name, model in models.items():
    pipe = Pipeline([("prep", preprocess), ("model", model)])
    pipe.fit(X_train, y_train)
    pred = pipe.predict(X_test)

    print("=" * 50)
    print(name)
    print(classification_report(y_test, pred, target_names=["Safe", "Phishing"], digits=3))
    print("Confusion matrix [rows = actual, cols = predicted]:")
    print(confusion_matrix(y_test, pred))

    joblib.dump(pipe, name.replace(" ", "_").lower() + ".pkl")

print("\nModels saved.")