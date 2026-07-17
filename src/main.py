import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# ------------------------------------
# Read Dataset
# ------------------------------------
df = pd.read_csv("../dataset/patient.csv")

# ------------------------------------
# Display Dataset
# ------------------------------------
print("===== First 5 Rows =====")
print(df.head())

print("\n===== Dataset Information =====")
df.info()

print("\n===== Rows & Columns =====")
print(df.shape)

print("\n===== Column Names =====")
print(df.columns)

print("\n===== Missing Values =====")
print(df.isnull().sum())

# ------------------------------------
# Statistics
# ------------------------------------
print("\n===== Statistical Summary =====")
print(df.describe())

print("\nAverage Age:", df["Age"].mean())
print("Maximum Age:", df["Age"].max())
print("Minimum Age:", df["Age"].min())

print("\nCOVID Result Count:")
print(df["COVID_Result"].value_counts())

print("\nGender Count:")
print(df["Gender"].value_counts())

# ------------------------------------
# Graph 1 - COVID Result
# ------------------------------------
plt.figure(figsize=(6,4))
df["COVID_Result"].value_counts().plot(kind="bar")
plt.title("COVID-19 Test Result Count")
plt.xlabel("COVID Result")
plt.ylabel("Number of Patients")
plt.grid(True)
plt.savefig("../graphs/covid_result_bar.png")
plt.show()

# ------------------------------------
# Graph 2 - Gender Distribution
# ------------------------------------
plt.figure(figsize=(6,6))
df["Gender"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Gender Distribution")
plt.ylabel("")
plt.savefig("../graphs/gender_pie.png")
plt.show()

# ------------------------------------
# Graph 3 - Age Distribution
# ------------------------------------
plt.figure(figsize=(6,4))
plt.hist(df["Age"], bins=5)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Patients")
plt.grid(True)
plt.savefig("../graphs/age_histogram.png")
plt.show()

# ------------------------------------
# Graph 4 - Fever Cases
# ------------------------------------
plt.figure(figsize=(6,4))
df["Fever"].value_counts().plot(kind="bar")
plt.title("Fever Cases")
plt.xlabel("Fever")
plt.ylabel("Number of Patients")
plt.grid(True)
plt.savefig("../graphs/fever_bar.png")
plt.show()

# ------------------------------------
# Machine Learning
# ------------------------------------
ml_df = df.copy()

# Remove Patient_ID before encoding
if "Patient_ID" in ml_df.columns:
    ml_df = ml_df.drop("Patient_ID", axis=1)

# Encode all object (text) columns
encoder = LabelEncoder()

for column in ml_df.columns:
    if ml_df[column].dtype == "object":
        ml_df[column] = encoder.fit_transform(ml_df[column])

# Features & Target
X = ml_df.drop("COVID_Result", axis=1)
y = ml_df["COVID_Result"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42
)

# Train Model
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\n==============================")
print(" MACHINE LEARNING RESULTS")
print("==============================")
print("Model    : Decision Tree")
print("Accuracy :", round(accuracy * 100, 2), "%")
print("==============================")

print("\nProject Executed Successfully!")
print("Graphs saved successfully in the 'graphs' folder.")
