from flask import Flask, render_template, request
from model import get_accuracy

app = Flask(__name__)

def calculate_sleep_score(sleep_hours, screen_time_minutes, exercise_minutes, stress):
    score = 100

    # Sleep hours effect
    if sleep_hours < 5:
        score -= 30
    elif sleep_hours < 6:
        score -= 20
    elif sleep_hours < 7:
        score -= 10
    elif sleep_hours > 9:
        score -= 5

    # Screen time effect
    if screen_time_minutes > 180:
        score -= 20
    elif screen_time_minutes > 120:
        score -= 15
    elif screen_time_minutes > 60:
        score -= 8

    # Exercise effect
    if exercise_minutes < 10:
        score -= 15
    elif exercise_minutes < 20:
        score -= 8
    elif exercise_minutes >= 30:
        score += 5

    # Stress effect
    if stress >= 9:
        score -= 25
    elif stress >= 7:
        score -= 18
    elif stress >= 5:
        score -= 10
    elif stress <= 3:
        score += 5

    # Keep score within 0 to 100
    if score > 100:
        score = 100
    if score < 0:
        score = 0

    return round(score, 1)

def get_sleep_quality(score):
    if score >= 85:
        return "Good"
    elif score >= 60:
        return "Average"
    else:
        return "Poor"

def get_improvement_tips(score, sleep_hours, screen_time_minutes, exercise_minutes, stress):
    tips = []

    if sleep_hours < 7:
        tips.append("Try to increase your sleep duration and maintain a fixed bedtime.")
    if screen_time_minutes > 60:
        tips.append("Reduce screen time before bed, especially mobile or laptop usage.")
    if exercise_minutes < 20:
        tips.append("Increase physical activity or exercise during the day.")
    if stress >= 5:
        tips.append("Practice stress management techniques like meditation or relaxation.")

    if not tips:
        tips.append("Your routine looks healthy. Keep maintaining the same lifestyle.")

    if score >= 85:
        summary = "Your sleep pattern looks healthy and balanced."
    elif score >= 60:
        summary = "Your sleep quality is moderate. Small lifestyle improvements can make it better."
    else:
        summary = "Your sleep quality needs improvement. Focus on better sleep habits and lower stress."

    return summary, tips

@app.route('/')
def home():
    return render_template('index.html', accuracy=get_accuracy())

@app.route('/predict', methods=['POST'])
def predict():
    sleep_hours = float(request.form['sleep_hours'])
    screen_time = float(request.form['screen_time'])   # minutes
    exercise = float(request.form['exercise'])         # minutes
    stress = float(request.form['stress'])

    score = calculate_sleep_score(sleep_hours, screen_time, exercise, stress)
    quality = get_sleep_quality(score)
    summary, tips = get_improvement_tips(score, sleep_hours, screen_time, exercise, stress)

    return render_template(
        'result.html',
        accuracy=get_accuracy(),
        sleep_hours=sleep_hours,
        screen_time=screen_time,
        exercise=exercise,
        stress=stress,
        score=score,
        quality=quality,
        summary=summary,
        tips=tips
    )

if __name__ == "__main__":
    app.run(debug=True)