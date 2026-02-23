from flask import Flask, render_template, request, session, redirect, url_for
from model import predict_performance, train_model

app = Flask(__name__)
app.secret_key = 'your_secret_key'

model = train_model()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        session['user'] = request.form['username']
        session['role'] = request.form.get('role', 'student')  # Add role selection
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    if session.get('role') == 'teacher':
        # Aggregate stats for teacher
        history = session.get('history', [])
        at_risk_count = sum(1 for h in history if h['category'] == 'At-Risk')
        critical_count = sum(1 for h in history if h['category'] == 'Critical')
        return render_template('teacher_dashboard.html', at_risk=at_risk_count, critical=critical_count, history=history)
    stats = {'total_predictions': len(session.get('history', [])), 'avg_marks': 85}
    return render_template('dashboard.html', stats=stats)

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if 'user' not in session:
        return redirect(url_for('login'))
    if request.method == 'POST':
        attendance = float(request.form['attendance'])
        internal_marks = float(request.form['internal_marks'])
        assignment = float(request.form['assignment'])
        study_hours = float(request.form['study_hours'])
        
        category = predict_performance(model, attendance, internal_marks, assignment, study_hours)
        
        # Suggestions based on category
        suggestions = {
            'Safe': ["Keep up the excellent work! Maintain high attendance and study habits."],
            'At-Risk': ["Focus on improving attendance and assignments. Seek tutoring if needed."],
            'Critical': ["Immediate action required: Increase study hours, attend classes regularly, and review weak areas."]
        }[category]
        
        history = session.get('history', [])
        history.append({
            'attendance': attendance, 'internal_marks': internal_marks, 'assignment': assignment, 'study_hours': study_hours,
            'category': category, 'suggestions': suggestions
        })
        session['history'] = history
        
        return render_template('result.html', category=category, suggestions=suggestions, user=session['user'])
    return render_template('predict.html')

@app.route('/history')
def history():
    if 'user' not in session:
        return redirect(url_for('login'))
    history = session.get('history', [])
    return render_template('history.html', history=history)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
    
        
