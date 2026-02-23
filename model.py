import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

def train_model():
    # Sample data (expand with real student data)
    data = {
        'Attendance': [80, 85, 90, 95, 100, 85, 90, 95, 100, 95, 70, 75, 60, 65, 50],
        'Internal_Marks': [50, 60, 70, 80, 90, 75, 85, 95, 100, 98, 40, 55, 30, 45, 20],
        'Assignment': [5, 6, 7, 8, 9, 7, 8, 9, 10, 9, 4, 5, 3, 4, 2],
        'Study_Hours': [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 10, 15, 5, 10, 5],
        'Category': ['Critical', 'At-Risk', 'Safe', 'Safe', 'Safe', 'At-Risk', 'Safe', 'Safe', 'Safe', 'Safe', 'Critical', 'At-Risk', 'Critical', 'Critical', 'Critical']  # Labels
    }
    df = pd.DataFrame(data)
    X = df[['Attendance', 'Internal_Marks', 'Assignment', 'Study_Hours']]
    y = df['Category']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)
    return model

def predict_performance(model, attendance, internal_marks, assignment, study_hours):
    prediction = model.predict([[attendance, internal_marks, assignment, study_hours]])
    return prediction[0]  # Returns 'Safe', 'At-Risk', or 'Critical'