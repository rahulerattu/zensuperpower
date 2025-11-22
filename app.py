from flask import Flask, render_template, request, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import secrets
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', secrets.token_hex(16))
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///zen_test.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Model
class TestResult(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    linguistic_score = db.Column(db.Integer, default=0)
    logical_score = db.Column(db.Integer, default=0)
    spatial_score = db.Column(db.Integer, default=0)
    musical_score = db.Column(db.Integer, default=0)
    kinesthetic_score = db.Column(db.Integer, default=0)
    interpersonal_score = db.Column(db.Integer, default=0)
    intrapersonal_score = db.Column(db.Integer, default=0)
    naturalistic_score = db.Column(db.Integer, default=0)
    total_score = db.Column(db.Integer, default=0)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

# Test Data
TEST_DATA = {
    "linguistic": {
        "name": "Word Wizard",
        "icon": "📚",
        "color": "#FF6B6B",
        "timer": 60,
        "description": "Test your language and word skills!",
        "questions": [
            {
                "type": "word_analogy",
                "question": "Cat is to Kitten as Dog is to ___",
                "options": ["Puppy", "Pup", "Cub", "Baby"],
                "correct": 0
            },
            {
                "type": "sentence_complete",
                "question": "The opposite of 'ancient' is:",
                "options": ["Modern", "Old", "Historic", "Classic"],
                "correct": 0
            },
            {
                "type": "word_puzzle",
                "question": "Unscramble the word: KBOO",
                "options": ["BOOK", "KOOB", "BOKO", "OKOB"],
                "correct": 0
            }
        ]
    },
    "logical": {
        "name": "Logic Master",
        "icon": "🧮",
        "color": "#4ECDC4",
        "timer": 90,
        "description": "Solve logical puzzles and patterns!",
        "questions": [
            {
                "type": "sequence",
                "question": "What comes next? 2, 4, 8, 16, ___",
                "options": ["24", "32", "20", "18"],
                "correct": 1
            },
            {
                "type": "pattern",
                "question": "If all Bloops are Razzies and all Razzies are Lazzies, then all Bloops are definitely Lazzies?",
                "options": ["True", "False", "Maybe", "Cannot determine"],
                "correct": 0
            },
            {
                "type": "math_puzzle",
                "question": "What is 15% of 200?",
                "options": ["20", "30", "25", "35"],
                "correct": 1
            }
        ]
    },
    "spatial": {
        "name": "Vision Virtuoso",
        "icon": "🎨",
        "color": "#95E1D3",
        "timer": 60,
        "description": "Test your visual and spatial abilities!",
        "questions": [
            {
                "type": "shape_rotation",
                "question": "Which shape is a square rotated 45 degrees?",
                "options": ["Diamond", "Rectangle", "Triangle", "Circle"],
                "correct": 0
            },
            {
                "type": "pattern_match",
                "question": "Which piece completes a square puzzle?",
                "options": ["Triangle", "Square", "Circle", "Pentagon"],
                "correct": 1
            },
            {
                "type": "mental_rotation",
                "question": "A cube has 6 faces. How many edges does it have?",
                "options": ["8", "10", "12", "14"],
                "correct": 2
            }
        ]
    },
    "musical": {
        "name": "Melody Maestro",
        "icon": "🎵",
        "color": "#F38181",
        "timer": 60,
        "description": "Explore your musical intelligence!",
        "questions": [
            {
                "type": "rhythm_pattern",
                "question": "Which pattern represents: Quarter, Quarter, Half note?",
                "options": ["♩ ♩ 𝅗𝅥", "♩ ♩ ♩", "𝅗𝅥 ♩ ♩", "♩ 𝅗𝅥 ♩"],
                "correct": 0
            },
            {
                "type": "pitch_recognition",
                "question": "In a major scale, which note comes after 'Do Re Mi'?",
                "options": ["Fa", "So", "La", "Ti"],
                "correct": 0
            },
            {
                "type": "genre_identify",
                "question": "Which genre typically uses 4/4 time signature and electric guitars?",
                "options": ["Rock", "Classical", "Jazz", "Blues"],
                "correct": 0
            }
        ]
    },
    "kinesthetic": {
        "name": "Motion Champion",
        "icon": "⚽",
        "color": "#AA96DA",
        "timer": 60,
        "description": "Test your body-movement intelligence!",
        "questions": [
            {
                "type": "gesture_sequence",
                "question": "How quickly can you learn a new dance move?",
                "options": ["Very quickly", "Quickly", "Average", "Slowly"],
                "correct": 0
            },
            {
                "type": "coordination",
                "question": "How comfortable are you with activities requiring hand-eye coordination?",
                "options": ["Very comfortable", "Comfortable", "Somewhat comfortable", "Not comfortable"],
                "correct": 0
            },
            {
                "type": "physical_memory",
                "question": "Do you prefer learning by doing rather than reading?",
                "options": ["Strongly agree", "Agree", "Neutral", "Disagree"],
                "correct": 0
            }
        ]
    },
    "interpersonal": {
        "name": "Social Star",
        "icon": "👥",
        "color": "#FCBAD3",
        "timer": 60,
        "description": "Measure your people skills!",
        "questions": [
            {
                "type": "emotion_recognition",
                "question": "A colleague looks stressed. What's your first reaction?",
                "options": ["Ask if they're okay", "Give them space", "Tell a manager", "Ignore it"],
                "correct": 0
            },
            {
                "type": "social_situation",
                "question": "In a group project, you naturally:",
                "options": ["Coordinate everyone", "Support others", "Focus on your part", "Avoid interaction"],
                "correct": 0
            },
            {
                "type": "empathy_test",
                "question": "Your friend cancels plans last minute. Your first thought:",
                "options": ["Wonder if they're okay", "Feel annoyed", "Make other plans", "Don't care"],
                "correct": 0
            }
        ]
    },
    "intrapersonal": {
        "name": "Self-Sage",
        "icon": "🧘",
        "color": "#A8E6CF",
        "timer": 60,
        "description": "Understand your self-awareness!",
        "questions": [
            {
                "type": "self_awareness",
                "question": "How often do you reflect on your emotions and behaviors?",
                "options": ["Daily", "Weekly", "Occasionally", "Rarely"],
                "correct": 0
            },
            {
                "type": "goal_setting",
                "question": "When setting personal goals, you:",
                "options": ["Plan detailed steps", "Set general direction", "Go with flow", "Avoid planning"],
                "correct": 0
            },
            {
                "type": "self_motivation",
                "question": "What motivates you most?",
                "options": ["Personal growth", "External rewards", "Helping others", "Competition"],
                "correct": 0
            }
        ]
    },
    "naturalistic": {
        "name": "Nature Navigator",
        "icon": "🌿",
        "color": "#82C4C3",
        "timer": 60,
        "description": "Explore your connection with nature!",
        "questions": [
            {
                "type": "pattern_nature",
                "question": "Which of these is a mammal?",
                "options": ["Dolphin", "Shark", "Goldfish", "Octopus"],
                "correct": 0
            },
            {
                "type": "classification",
                "question": "What do all plants need to survive?",
                "options": ["Sunlight, Water, CO2", "Only water", "Only sunlight", "Only soil"],
                "correct": 0
            },
            {
                "type": "observation",
                "question": "How do you feel spending time in nature?",
                "options": ["Energized & calm", "Relaxed", "Neutral", "Prefer indoors"],
                "correct": 0
            }
        ]
    }
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/test')
def test_page():
    return render_template('test.html')

@app.route('/results')
def results_page():
    return render_template('results.html')

@app.route('/api/start_test', methods=['POST'])
def start_test():
    data = request.json
    session['user_data'] = {
        'name': data['name'],
        'age': data['age'],
        'gender': data['gender'],
        'email': data['email']
    }
    session['scores'] = {key: 0 for key in TEST_DATA.keys()}
    return jsonify({'status': 'success'})

@app.route('/api/get_test/<test_type>')
def get_test(test_type):
    if test_type in TEST_DATA:
        return jsonify(TEST_DATA[test_type])
    return jsonify({'error': 'Test not found'}), 404

@app.route('/api/submit_answer', methods=['POST'])
def submit_answer():
    data = request.json
    test_type = data['test_type']
    answers = data['answers']
    
    score = 0
    max_score = len(TEST_DATA[test_type]['questions'])
    
    for i, answer in enumerate(answers):
        if i < len(TEST_DATA[test_type]['questions']):
            if answer == TEST_DATA[test_type]['questions'][i]['correct']:
                score += 1
    
    if 'scores' not in session:
        session['scores'] = {}
    
    session['scores'][test_type] = score
    session.modified = True
    
    return jsonify({'score': score, 'max_score': max_score})

@app.route('/api/finish_test', methods=['POST'])
def finish_test():
    user_data = session.get('user_data', {})
    scores = session.get('scores', {})
    
    # Save to database
    result = TestResult(
        name=user_data.get('name', 'Anonymous'),
        age=user_data.get('age', 0),
        gender=user_data.get('gender', 'Not specified'),
        email=user_data.get('email', ''),
        linguistic_score=scores.get('linguistic', 0),
        logical_score=scores.get('logical', 0),
        spatial_score=scores.get('spatial', 0),
        musical_score=scores.get('musical', 0),
        kinesthetic_score=scores.get('kinesthetic', 0),
        interpersonal_score=scores.get('interpersonal', 0),
        intrapersonal_score=scores.get('intrapersonal', 0),
        naturalistic_score=scores.get('naturalistic', 0),
        total_score=sum(scores.values())
    )
    
    db.session.add(result)
    db.session.commit()
    
    return jsonify({
        'user_data': user_data,
        'scores': scores,
        'total_score': sum(scores.values()),
        'max_total': sum(len(test['questions']) for test in TEST_DATA.values())
    })

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
