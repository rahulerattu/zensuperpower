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

# Enhanced Test Data with Multimodal Questions
TEST_DATA = {
    "linguistic": {
        "name": "Word Wizard",
        "icon": "📚",
        "color": "#FF6B6B",
        "timer": 90,
        "description": "Test your language and word mastery!",
        "questions": [
            {
                "type": "analogy",
                "question": "Doctor is to Hospital as Teacher is to ___",
                "options": ["School", "Office", "Store", "Library"],
                "correct": 0
            },
            {
                "type": "word_formation",
                "question": "Which word can be formed by rearranging the letters: L I S T E N",
                "options": ["SILENT", "LISTEN", "ENLIST", "All of the above"],
                "correct": 3
            },
            {
                "type": "synonym",
                "question": "What is the best synonym for 'BRAVE'?",
                "options": ["Scared", "Courageous", "Timid", "Weak"],
                "correct": 1
            },
            {
                "type": "sentence_completion",
                "question": "Despite the rain, the game continued ___",
                "options": ["although", "because", "nevertheless", "however"],
                "correct": 2
            }
        ]
    },
    "logical": {
        "name": "Logic Master",
        "icon": "🧮",
        "color": "#4ECDC4",
        "timer": 120,
        "description": "Challenge your logical reasoning!",
        "questions": [
            {
                "type": "number_sequence",
                "question": "What's the next number? 2, 6, 12, 20, 30, ___",
                "options": ["38", "40", "42", "44"],
                "correct": 2,
                "explanation": "Pattern: +4, +6, +8, +10, +12"
            },
            {
                "type": "logical_deduction",
                "question": "All roses are flowers. Some flowers fade quickly. Therefore:",
                "options": [
                    "All roses fade quickly",
                    "Some roses may fade quickly",
                    "No roses fade quickly",
                    "All flowers are roses"
                ],
                "correct": 1
            },
            {
                "type": "pattern_recognition",
                "question": "If 3 cats catch 3 mice in 3 minutes, how many cats are needed to catch 100 mice in 100 minutes?",
                "options": ["100 cats", "33 cats", "3 cats", "10 cats"],
                "correct": 2
            },
            {
                "type": "grid_puzzle",
                "question": "In a 3x3 grid, if each row, column, and diagonal must sum to 15, and you have 5 in the center, what goes in the top-left corner?",
                "options": ["2", "4", "6", "8"],
                "correct": 1,
                "hint": "Magic square pattern"
            }
        ]
    },
    "spatial": {
        "name": "Vision Virtuoso",
        "icon": "🎨",
        "color": "#95E1D3",
        "timer": 90,
        "description": "Test your visual-spatial skills!",
        "questions": [
            {
                "type": "mental_rotation",
                "question": "If you rotate a square 45 degrees, what shape does it appear to be?",
                "options": ["Diamond", "Rectangle", "Pentagon", "Hexagon"],
                "correct": 0
            },
            {
                "type": "3d_visualization",
                "question": "A cube is painted red on all sides and cut into 27 smaller cubes. How many small cubes have exactly 2 red faces?",
                "options": ["6", "8", "12", "24"],
                "correct": 2
            },
            {
                "type": "pattern_completion",
                "question": "Which pattern completes the sequence: ○ ◐ ● ◑ ○ ?",
                "options": ["◐", "●", "◑", "○"],
                "correct": 0
            },
            {
                "type": "map_reading",
                "question": "If you're facing North and turn 90° clockwise, then 180° counterclockwise, which direction are you facing?",
                "options": ["North", "South", "East", "West"],
                "correct": 3
            }
        ]
    },
    "musical": {
        "name": "Melody Maestro",
        "icon": "🎵",
        "color": "#F38181",
        "timer": 90,
        "description": "Discover your musical intelligence!",
        "questions": [
            {
                "type": "rhythm_pattern",
                "question": "Listen to this rhythm pattern: 🎵 👏 👏 | 🎵 🎵 👏 | Which matches?",
                "options": [
                    "Short-Long-Long | Short-Short-Long",
                    "Long-Short-Short | Long-Long-Short",
                    "Short-Short-Long | Short-Long-Long",
                    "Long-Long-Short | Short-Short-Long"
                ],
                "correct": 1,
                "audio": true
            },
            {
                "type": "pitch_recognition",
                "question": "Which sequence goes from LOW to HIGH pitch?",
                "options": [
                    "Do - Re - Mi - Fa",
                    "Fa - Mi - Re - Do",
                    "Mi - Do - Fa - Re",
                    "Re - Fa - Do - Mi"
                ],
                "correct": 0
            },
            {
                "type": "tempo_identification",
                "question": "If you clap twice per second, what's your tempo?",
                "options": ["60 BPM", "90 BPM", "120 BPM", "180 BPM"],
                "correct": 2,
                "hint": "BPM = Beats Per Minute"
            },
            {
                "type": "musical_memory",
                "question": "Which instrument family does the TRUMPET belong to?",
                "options": ["Strings", "Brass", "Woodwind", "Percussion"],
                "correct": 1
            }
        ]
    },
    "kinesthetic": {
        "name": "Motion Champion",
        "icon": "⚽",
        "color": "#AA96DA",
        "timer": 90,
        "description": "Test your body-movement intelligence!",
        "questions": [
            {
                "type": "coordination_test",
                "question": "Tap your screen/click as many times as you can in 5 seconds!",
                "options": ["Ready!", "Let's Go!", "Start!", "Begin!"],
                "correct": 0,
                "interactive": true,
                "test_type": "tapping"
            },
            {
                "type": "body_awareness",
                "question": "Which activity requires the MOST hand-eye coordination?",
                "options": ["Reading a book", "Playing tennis", "Listening to music", "Sitting quietly"],
                "correct": 1
            },
            {
                "type": "movement_sequence",
                "question": "Remember this sequence: Jump - Clap - Turn - Squat. Which comes third?",
                "options": ["Jump", "Clap", "Turn", "Squat"],
                "correct": 2
            },
            {
                "type": "physical_learning",
                "question": "How do you learn a new dance move best?",
                "options": [
                    "Reading instructions",
                    "Watching and copying",
                    "Listening to description",
                    "Thinking about it"
                ],
                "correct": 1
            }
        ]
    },
    "interpersonal": {
        "name": "Social Star",
        "icon": "👥",
        "color": "#FCBAD3",
        "timer": 90,
        "description": "Measure your people skills!",
        "questions": [
            {
                "type": "emotion_recognition",
                "question": "Your friend is smiling but their eyes look sad. What might they be feeling?",
                "options": [
                    "Genuinely happy",
                    "Hiding sadness",
                    "Angry",
                    "Confused"
                ],
                "correct": 1
            },
            {
                "type": "social_situation",
                "question": "In a group project with 5 people, one person isn't participating. What do you do first?",
                "options": [
                    "Ignore them",
                    "Tell the teacher immediately",
                    "Talk to them privately",
                    "Do their work for them"
                ],
                "correct": 2
            },
            {
                "type": "empathy_test",
                "question": "A classmate gets a bad grade and looks upset. Your first instinct is to:",
                "options": [
                    "Ask if they want to talk",
                    "Tell others about it",
                    "Brag about your good grade",
                    "Ignore them"
                ],
                "correct": 0
            },
            {
                "type": "conflict_resolution",
                "question": "Two friends are arguing. The BEST way to help is:",
                "options": [
                    "Take one person's side",
                    "Help them understand each other",
                    "Walk away",
                    "Tell them to stop"
                ],
                "correct": 1
            }
        ]
    },
    "intrapersonal": {
        "name": "Self-Sage",
        "icon": "🧘",
        "color": "#A8E6CF",
        "timer": 90,
        "description": "Understand your self-awareness!",
        "questions": [
            {
                "type": "self_awareness",
                "question": "When you make a mistake, you usually:",
                "options": [
                    "Reflect on what went wrong",
                    "Blame others",
                    "Ignore it",
                    "Give up"
                ],
                "correct": 0
            },
            {
                "type": "goal_setting",
                "question": "When setting a personal goal, what's MOST important?",
                "options": [
                    "Making it impressive",
                    "Understanding why it matters to YOU",
                    "Copying others' goals",
                    "Choosing the easiest goal"
                ],
                "correct": 1
            },
            {
                "type": "emotional_intelligence",
                "question": "You feel angry. The BEST first step is:",
                "options": [
                    "Act on it immediately",
                    "Understand why you're angry",
                    "Suppress the feeling",
                    "Blame someone"
                ],
                "correct": 1
            },
            {
                "type": "self_motivation",
                "question": "What motivates you MOST to learn something new?",
                "options": [
                    "Personal curiosity and growth",
                    "Getting rewards",
                    "Competing with others",
                    "Avoiding punishment"
                ],
                "correct": 0
            }
        ]
    },
    "naturalistic": {
        "name": "Nature Navigator",
        "icon": "🌿",
        "color": "#82C4C3",
        "timer": 90,
        "description": "Test your connection with nature!",
        "questions": [
            {
                "type": "classification",
                "question": "Which of these is NOT a mammal?",
                "options": ["Whale", "Bat", "Penguin", "Dolphin"],
                "correct": 2
            },
            {
                "type": "ecosystem_understanding",
                "question": "In a food chain: Grass → Rabbit → Fox, what is the Fox called?",
                "options": ["Producer", "Primary Consumer", "Secondary Consumer", "Decomposer"],
                "correct": 2
            },
            {
                "type": "pattern_nature",
                "question": "Why do birds migrate South in winter?",
                "options": [
                    "For vacation",
                    "To find food and warmth",
                    "To escape predators",
                    "They get lost"
                ],
                "correct": 1
            },
            {
                "type": "environmental_awareness",
                "question": "Which action helps the environment MOST?",
                "options": [
                    "Using plastic bags once",
                    "Recycling paper and plastic",
                    "Leaving lights on",
                    "Wasting water"
                ],
                "correct": 1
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
