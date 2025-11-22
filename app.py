from flask import Flask, render_template, request, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import secrets
import os

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///zen_test.db'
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

# Test Questions and Activities
TEST_DATA = {
    "linguistic": {
        "name": "Word Wizard",
        "icon": "📚",
        "color": "#FF6B6B",
        "timer": 60,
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
                "question": "Unscramble: KBOO",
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
                "options": ["True", "False"],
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
        "questions": [
            {
                "type": "shape_rotation",
                "question": "Which shape is the same as the original when rotated?",
                "image": "rotation",
                "options": ["A", "B", "C", "D"],
                "correct": 2
            },
            {
                "type": "pattern_match",
                "question": "Which piece completes the puzzle?",
                "options": ["Triangle", "Square", "Circle", "Pentagon"],
                "correct": 1
            },
            {
                "type": "mental_rotation",
                "question": "How many cubes are in this 3D structure?",
                "options": ["6", "7", "8", "9"],
                "correct": 2
            }
        ]
    },
    "musical": {
        "name": "Melody Maestro",
        "icon": "🎵",
        "color": "#F38181",
        "timer": 60,
        "questions": [
            {
                "type": "rhythm_pattern",
                "question": "Listen to the pattern and identify the rhythm:",
                "options": ["1-2-3-4", "1-2-1-2", "1-2-3-1-2-3", "1-1-2-3"],
                "correct": 0
            },
            {
                "type": "pitch_recognition",
                "question": "Which note is higher in pitch?",
                "options": ["First Note", "Second Note", "Same Pitch", "Cannot Determine"],
                "correct": 1
            },
            {
                "type": "genre_identify",
                "question": "What genre best describes this rhythm: 🎵 🎶 🎵 🎶",
                "options": ["Jazz", "Classical", "Rock", "Pop"],
                "correct": 0
            }
        ]
    },
    "kinesthetic": {
        "name": "Motion Champion",
        "icon": "⚽",
        "color": "#AA96DA",
        "timer": 60,
        "questions": [
            {
                "type": "gesture_sequence",
                "question": "Can you follow this action sequence? Clap - Snap - Stomp",
                "options": ["Yes, easy!", "Yes, with practice", "Somewhat difficult", "Very difficult"],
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
                "question": "How quickly do you learn physical activities like dance or sports?",
                "options": ["Very quickly", "Quickly", "Average pace", "Slowly"],
                "correct": 0
            }
        ]
    },
    "interpersonal": {
        "name": "Social Star",
        "icon": "👥",
        "color": "#FCBAD3",
        "timer": 60,
        "questions": [
            {
                "type": "emotion_recognition",
                "question": "Someone at work looks down and quiet. What do you do?",
                "options": ["Ask if they're okay", "Give them space", "Tell your manager", "Ignore it"],
                "correct": 0
            },
            {
                "type": "social_situation",
                "question": "In a group project, you naturally:",
                "options": ["Coordinate everyone", "Support others", "Focus on your part", "Lead discussions"],
                "correct": 0
            },
            {
                "type": "empathy_test",
                "question": "Your friend cancels plans last minute. Your first thought:",
                "options": ["Wonder if they're okay", "Feel annoyed", "Make other plans", "Ask what happened"],
                "correct": 0
            }
        ]
    },
    "intrapersonal": {
        "name": "Self-Sage",
        "icon": "🧘",
        "color": "#A8E6CF",
        "timer": 60,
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
                "options": ["Plan detailed steps", "Set general direction", "Go with the flow", "Avoid planning"],
                "correct": 0
            },
            {
                "type": "self_motivation",
                "question": "What motivates you most?",
                "options": ["Personal growth", "External rewards", "Helping others", "Avoiding failure"],
                "correct": 0
            }
        ]
    },
    "naturalistic": {
        "name": "Nature Navigator",
        "icon": "🌿",
        "color": "#82C4C3",
        "timer": 60,
        "questions": [
            {
                "type": "pattern_nature",
                "question": "Which animal is a mammal?",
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

@app.route('/start_test', methods=['POST'])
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

@app.route('/get_test/<test_type>')
def get_test(test_type):
    if test_type in TEST_DATA:
        return jsonify(TEST_DATA[test_type])
    return jsonify({'error': 'Test not found'}), 404

@app.route('/submit_answer', methods=['POST'])
def submit_answer():
    data = request.json
    test_type = data['test_type']
    answers = data['answers']
    
    score = 0
    max_score = len(TEST_DATA[test_type]['questions'])
    
    for i, answer in enumerate(answers):
        if answer == TEST_DATA[test_type]['questions'][i]['correct']:
            score += 1
    
    session['scores'][test_type] = score
    session.modified = True
    
    return jsonify({'score': score, 'max_score': max_score})

@app.route('/finish_test', methods=['POST'])
def finish_test():
    user_data = session.get('user_data', {})
    scores = session.get('scores', {})
    
    # Save to database
    result = TestResult(
        name=user_data['name'],
        age=user_data['age'],
        gender=user_data['gender'],
        email=user_data['email'],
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

# HTML Template
@app.route('/templates/index.html')
def get_template():
    return '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Zen - Know Your Superpower in 10 Minutes</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            overflow-x: hidden;
        }

        .container {
            max-width: 900px;
            margin: 0 auto;
            padding: 20px;
        }

        .screen {
            display: none;
            animation: fadeIn 0.5s ease-in;
        }

        .screen.active {
            display: block;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }

        /* Welcome Screen */
        .welcome-screen {
            text-align: center;
            padding: 40px 20px;
        }

        .penguin-container {
            width: 200px;
            height: 200px;
            margin: 0 auto 30px;
            animation: bounce 2s infinite;
        }

        @keyframes bounce {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-20px); }
        }

        .penguin {
            width: 100%;
            height: 100%;
            background: white;
            border-radius: 50% 50% 45% 45%;
            position: relative;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        }

        .penguin-head {
            width: 70%;
            height: 60%;
            background: #2c3e50;
            border-radius: 50%;
            position: absolute;
            top: 0;
            left: 15%;
        }

        .penguin-face {
            width: 60%;
            height: 50%;
            background: white;
            border-radius: 50%;
            position: absolute;
            top: 30%;
            left: 20%;
        }

        .penguin-eye {
            width: 20px;
            height: 20px;
            background: black;
            border-radius: 50%;
            position: absolute;
            top: 40%;
        }

        .penguin-eye.left { left: 25%; }
        .penguin-eye.right { right: 25%; }

        .penguin-eye::after {
            content: '';
            width: 8px;
            height: 8px;
            background: white;
            border-radius: 50%;
            position: absolute;
            top: 3px;
            left: 3px;
        }

        .penguin-beak {
            width: 0;
            height: 0;
            border-left: 10px solid transparent;
            border-right: 10px solid transparent;
            border-top: 15px solid #ff6b35;
            position: absolute;
            bottom: 35%;
            left: 50%;
            transform: translateX(-50%);
        }

        .title {
            font-size: 2.5em;
            color: white;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }

        .subtitle {
            font-size: 1.2em;
            color: #f0f0f0;
            margin-bottom: 40px;
        }

        .form-card {
            background: white;
            border-radius: 20px;
            padding: 40px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            max-width: 500px;
            margin: 0 auto;
        }

        .form-group {
            margin-bottom: 25px;
            text-align: left;
        }

        .form-group label {
            display: block;
            margin-bottom: 8px;
            color: #333;
            font-weight: 600;
        }

        .form-group input, .form-group select {
            width: 100%;
            padding: 12px 15px;
            border: 2px solid #e0e0e0;
            border-radius: 10px;
            font-size: 16px;
            transition: border-color 0.3s;
        }

        .form-group input:focus, .form-group select:focus {
            outline: none;
            border-color: #667eea;
        }

        .btn {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 15px 40px;
            font-size: 18px;
            border-radius: 50px;
            cursor: pointer;
            transition: transform 0.3s, box-shadow 0.3s;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }

        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0,0,0,0.3);
        }

        /* Test Screen */
        .test-screen {
            background: white;
            border-radius: 20px;
            padding: 30px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        }

        .test-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 30px;
            padding-bottom: 20px;
            border-bottom: 2px solid #f0f0f0;
        }

        .test-info h2 {
            color: #333;
            margin-bottom: 5px;
        }

        .progress-bar {
            width: 100%;
            height: 10px;
            background: #e0e0e0;
            border-radius: 5px;
            margin: 20px 0;
            overflow: hidden;
        }

        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            transition: width 0.3s ease;
        }

        .timer {
            font-size: 2em;
            font-weight: bold;
            color: #667eea;
            text-align: center;
            margin: 20px 0;
        }

        .timer.warning {
            color: #ff6b6b;
            animation: pulse 1s infinite;
        }

        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.1); }
        }

        .question-card {
            background: #f8f9fa;
            border-radius: 15px;
            padding: 30px;
            margin-bottom: 20px;
        }

        .question-text {
            font-size: 1.3em;
            color: #333;
            margin-bottom: 25px;
        }

        .options {
            display: grid;
            gap: 15px;
        }

        .option-btn {
            background: white;
            border: 2px solid #e0e0e0;
            padding: 15px 20px;
            border-radius: 10px;
            cursor: pointer;
            transition: all 0.3s;
            text-align: left;
            font-size: 16px;
        }

        .option-btn:hover {
            border-color: #667eea;
            transform: translateX(5px);
        }

        .option-btn.selected {
            background: #667eea;
            color: white;
            border-color: #667eea;
        }

        .penguin-progress {
            text-align: center;
            margin: 30px 0;
        }

        .penguin-small {
            width: 80px;
            height: 80px;
            margin: 0 auto;
            position: relative;
        }

        .superpower-badge {
            position: absolute;
            top: -10px;
            right: -10px;
            width: 30px;
            height: 30px;
            background: gold;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 18px;
            animation: sparkle 1s infinite;
        }

        @keyframes sparkle {
            0%, 100% { transform: scale(1) rotate(0deg); }
            50% { transform: scale(1.2) rotate(180deg); }
        }

        /* Results Screen */
        .results-screen {
            background: white;
            border-radius: 20px;
            padding: 40px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            text-align: center;
        }

        .results-penguin {
            width: 200px;
            height: 200px;
            margin: 0 auto 30px;
            position: relative;
            animation: celebration 1s ease-in-out infinite;
        }

        @keyframes celebration {
            0%, 100% { transform: rotate(-5deg); }
            50% { transform: rotate(5deg); }
        }

        .superpowers-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin: 30px 0;
        }

        .superpower-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 15px;
            padding: 20px;
            transition: transform 0.3s;
        }

        .superpower-card:hover {
            transform: translateY(-5px);
        }

        .superpower-icon {
            font-size: 3em;
            margin-bottom: 10px;
        }

        .superpower-name {
            font-size: 1.2em;
            font-weight: bold;
            margin-bottom: 10px;
        }

        .superpower-score {
            font-size: 2em;
            font-weight: bold;
        }

        .stars {
            font-size: 2em;
            margin: 20px 0;
        }

        .confetti {
            position: fixed;
            width: 10px;
            height: 10px;
            background: #f0f;
            position: absolute;
            animation: confetti-fall 3s linear infinite;
        }

        @keyframes confetti-fall {
            to {
                transform: translateY(100vh) rotate(360deg);
                opacity: 0;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Welcome Screen -->
        <div class="screen active" id="welcome-screen">
            <div class="welcome-screen">
                <div class="penguin-container">
                    <div class="penguin">
                        <div class="penguin-head">
                            <div class="penguin-face">
                                <div class="penguin-eye left"></div>
                                <div class="penguin-eye right"></div>
                                <div class="penguin-beak"></div>
                            </div>
                        </div>
                    </div>
                </div>
                <h1 class="title">🌟 Zen - Know Your Superpower 🌟</h1>
                <p class="subtitle">Discover your unique intelligences in just 10 minutes with Hiusi the Penguin!</p>
                
                <div class="form-card">
                    <form id="user-form">
                        <div class="form-group">
                            <label for="name">Name</label>
                            <input type="text" id="name" required placeholder="Enter your name">
                        </div>
                        <div class="form-group">
                            <label for="age">Age</label>
                            <input type="number" id="age" required placeholder="Enter your age" min="5" max="100">
                        </div>
                        <div class="form-group">
                            <label for="gender">Gender</label>
                            <select id="gender" required>
                                <option value="">Select gender</option>
                                <option value="male">Male</option>
                                <option value="female">Female</option>
                                <option value="other">Other</option>
                                <option value="prefer-not-to-say">Prefer not to say</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label for="email">Email ID</label>
                            <input type="email" id="email" required placeholder="your.email@example.com">
                        </div>
                        <button type="submit" class="btn">Start Your Journey! 🚀</button>
                    </form>
                </div>
            </div>
        </div>

        <!-- Test Screen -->
        <div class="screen" id="test-screen">
            <div class="test-screen">
                <div class="test-header">
                    <div class="test-info">
                        <h2 id="test-title">Loading...</h2>
                        <p id="test-subtitle"></p>
                    </div>
                    <div class="timer" id="timer">60</div>
                </div>

                <div class="progress-bar">
                    <div class="progress-fill" id="progress-fill"></div>
                </div>

                <div class="penguin-progress">
                    <div class="penguin-small">
                        <div class="penguin">
                            <div class="penguin-head">
                                <div class="penguin-face">
                                    <div class="penguin-eye left"></div>
                                    <div class="penguin-eye right"></div>
                                    <div class="penguin-beak"></div>
                                </div>
                            </div>
                        </div>
                        <div class="superpower-badge" id="current-power"></div>
                    </div>
                    <p>Hiusi is gaining superpowers! ✨</p>
                </div>

                <div id="questions-container"></div>

                <button class="btn" id="submit-test" style="display:none;">Next Challenge →</button>
            </div>
        </div>

        <!-- Results Screen -->
        <div class="screen" id="results-screen">
            <div class="results-screen">
                <h1>🎉 Congratulations! 🎉</h1>
                <p style="font-size: 1.2em; color: #666; margin: 20px 0;">
                    You've completed your journey with Hiusi!
                </p>

                <div class="results-penguin">
                    <div class="penguin">
                        <div class="penguin-head">
                            <div class="penguin-face">
                                <div class="penguin-eye left"></div>
                                <div class="penguin-eye right"></div>
                                <div class="penguin-beak"></div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="stars" id="total-stars"></div>

                <h2 style="margin: 30px 0 20px;">Your Superpowers</h2>
                <div class="superpowers-grid" id="superpowers-grid"></div>

                <button class="btn" onclick="location.reload()">Take Test Again</button>
            </div>
        </div>
    </div>

    <script>
        const testSequence = ['linguistic', 'logical', 'spatial', 'musical', 'kinesthetic', 'interpersonal', 'intrapersonal', 'naturalistic'];
        let currentTestIndex = 0;
        let currentAnswers = [];
        let timerInterval;

        // Form submission
        document.getElementById('user-form').addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const userData = {
                name: document.getElementById('name').value,
                age: document.getElementById('age').value,
                gender: document.getElementById('gender').value,
                email: document.getElementById('email').value
            };

            const response = await fetch('/start_test', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(userData)
            });

            if (response.ok) {
                showScreen('test-screen');
                startTest();
            }
        });

        async function startTest() {
            if (currentTestIndex >= testSequence.length) {
                await finishAllTests();
                return;
            }

            const testType = testSequence[currentTestIndex];
            const response = await fetch(`/get_test/${testType}`);
            const testData = await response.json();

            displayTest(testData, testType);
        }

        function displayTest(testData, testType) {
            document.getElementById('test-title').textContent = testData.icon + ' ' + testData.name;
            document.getElementById('test-subtitle').textContent = `Test ${currentTestIndex + 1} of ${testSequence.length}`;
            document.getElementById('current-power').textContent = testData.icon;

            const progress = ((currentTestIndex) / testSequence.length) * 100;
            document.getElementById('progress-fill').style.width = progress + '%';

            currentAnswers = [];
            const container = document.getElementById('questions-container');
            container.innerHTML = '';

            testData.questions.forEach((q, index) => {
                const questionCard = document.createElement('div');
                questionCard.className = 'question-card';
                questionCard.innerHTML = `
                    <div class="question-text">${index + 1}. ${q.question}</div>
                    <div class="options">
                        ${q.options.map((opt, i) => `
                            <button class="option-btn" onclick="selectOption(${index}, ${i}, this)">
                                ${opt}
                            </button>
                        `).join('')}
                    </div>
                `;
                container.appendChild(questionCard);
            });

            startTimer(testData.timer);
        }

        function selectOption(questionIndex, optionIndex, button) {
            const questionCard = button.closest('.question-card');
            questionCard.querySelectorAll('.option-btn').forEach(btn => {
                btn.classList.remove('selected');
            });
            button.classList.add('selected');

            currentAnswers[questionIndex] = optionIndex;

            if (currentAnswers.filter(a => a !== undefined).length === testSequence.length) {
                document.getElementById('submit-test').style.display = 'block';
            }
        }

        function startTimer(seconds) {
            let timeLeft = seconds;
            const timerEl = document.getElementById('timer');
            timerEl.textContent = timeLeft;
            timerEl.classList.remove('warning');

            clearInterval(timerInterval);
            timerInterval = setInterval(() => {
                timeLeft--;
                timerEl.textContent = timeLeft;

                if (timeLeft <= 10) {
                    timerEl.classList.add('warning');
                }

                if (timeLeft <= 0) {
                    clearInterval(timerInterval);
                    submitCurrentTest();
                }
            }, 1000);
        }

        document.getElementById('submit-test').addEventListener('click', submitCurrentTest);

        async function submitCurrentTest() {
            clearInterval(timerInterval);

            const testType = testSequence[currentTestIndex];
            const response = await fetch('/submit_answer', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    test_type: testType,
                    answers: currentAnswers
                })
            });

            currentTestIndex++;
            document.getElementById('submit-test').style.display = 'none';

            setTimeout(() => {
                startTest();
            }, 500);
        }

        async function finishAllTests() {
            const response = await fetch('/finish_test', { method: 'POST' });
            const results = await response.json();

            displayResults(results);
        }

        function displayResults(results) {
            showScreen('results-screen');

            const totalStars = '⭐'.repeat(Math.min(10, Math.ceil(results.total_score / 3)));
            document.getElementById('total-stars').textContent = totalStars;

            const grid = document.getElementById('superpowers-grid');
            grid.innerHTML = '';

            const testTypes = ['linguistic', 'logical', 'spatial', 'musical', 'kinesthetic', 'interpersonal', 'intrapersonal', 'naturalistic'];
            const testNames = {
                linguistic: { name: 'Word Wizard', icon: '📚' },
                logical: { name: 'Logic Master', icon: '🧮' },
                spatial: { name: 'Vision Virtuoso', icon: '🎨' },
                musical: { name: 'Melody Maestro', icon: '🎵' },
                kinesthetic: { name: 'Motion Champion', icon: '⚽' },
                interpersonal: { name: 'Social Star', icon: '👥' },
                intrapersonal: { name: 'Self-Sage', icon: '🧘' },
                naturalistic: { name: 'Nature Navigator', icon: '🌿' }
            };

            testTypes.forEach(type => {
                const score = results.scores[type] || 0;
                const card = document.createElement('div');
                card.className = 'superpower-card';
                card.innerHTML = `
                    <div class="superpower-icon">${testNames[type].icon}</div>
                    <div class="superpower-name">${testNames[type].name}</div>
                    <div class="superpower-score">${score}/3</div>
                `;
                grid.appendChild(card);
            });

            createConfetti();
        }

        function showScreen(screenId) {
            document.querySelectorAll('.screen').forEach(screen => {
                screen.classList.remove('active');
            });
            document.getElementById(screenId).classList.add('active');
        }

        function createConfetti() {
            for (let i = 0; i < 50; i++) {
                const confetti = document.createElement('div');
                confetti.className = 'confetti';
                confetti.style.left = Math.random() * 100 + '%';
                confetti.style.background = ['#ff6b6b', '#4ecdc4', '#45b7d1', '#f9ca24', '#6c5ce7'][Math.floor(Math.random() * 5)];
                confetti.style.animationDelay = Math.random() * 3 + 's';
                document.body.appendChild(confetti);

                setTimeout(() => confetti.remove(), 3000);
            }
        }
    </script>
</body>
</html>
    '''

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))