import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Sample dataset
data = {
    "interest": [1, 1, 2, 3, 4, 5],
    "career": [
        "Software Engineer",
        "Data Scientist",
        "Doctor",
        "Business Manager",
        "Designer",
        "Civil Services"
    ]
}

df = pd.DataFrame(data)

X = df[["interest"]]
y = df["career"]

model = DecisionTreeClassifier()
model.fit(X, y)

print("Career Prediction System\n")
interest = int(input("Enter interest code (1-Tech,2-Med,3-Business,4-Arts,5-Govt): "))

prediction = model.predict([[interest]])
print("Predicted Career:", prediction[0])
