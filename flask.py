# app.py (Flask Web Application)
from flask import Flask, render_template, jsonify, request
import datetime

app = Flask(__name__)

class WebVideoGenerator:
    def __init__(self, year, month, day, name="Guest"):
        self.birthday = datetime.date(year, month, day)
        self.name = name
        self.age = self.calculate_age()
        
    def calculate_age(self):
        today = datetime.date.today()
        return today.year - self.birthday.year - (
            (today.month, today.day) < (self.birthday.month, self.birthday.day))
    
    def generate_video_data(self):
        return {
            "name": self.name,
            "birth_date": self.birthday.strftime("%B %d, %Y"),
            "age": self.age,
            "zodiac": self.get_zodiac(),
            "milestone": self.get_milestone(),
            "video_url": self.generate_video_url()
        }
    
    def get_zodiac(self):
        # Simplified zodiac calculation
        signs = [
            (1, 20, "Capricorn"), (2, 19, "Aquarius"),
            (3, 21, "Pisces"), (4, 20, "Aries"),
            (5, 21, "Taurus"), (6, 21, "Gemini"),
            (7, 23, "Cancer"), (8, 23, "Leo"),
            (9, 23, "Virgo"), (10, 23, "Libra"),
            (11, 22, "Scorpio"), (12, 22, "Sagittarius")
        ]
        month_day = (self.birthday.month, self.birthday.day)
        for i, (month, day, sign) in enumerate(signs):
            if month_day <= (month, day):
                return sign
        return "Capricorn"
    
    def get_milestone(self):
        if self.age == 18:
            return "Legal Adult! 🎊"
        elif self.age == 21:
            return "Cheers to 21! 🥂"
        elif self.age == 30:
            return "Welcome to 30s! ✨"
        elif self.age >= 65:
            return "Retirement Age! 👴"
        else:
            return f"{self.age} amazing years! 🎉"
    
    def generate_video_url(self):
        # In a real app, this would generate an actual video
        return f"/static/birthday_video_{self.age}.mp4"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    try:
        generator = WebVideoGenerator(
            year=int(data['year']),
            month=int(data['month']),
            day=int(data['day']),
            name=data.get('name', 'Friend')
        )
        return jsonify(generator.generate_video_data())
    except:
        return jsonify({"error": "Invalid date"}), 400

if __name__ == '__main__':
    app.run(debug=True)