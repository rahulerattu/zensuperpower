from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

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

    def __repr__(self):
        return f'<TestResult {self.name} - {self.total_score}>'

# Test Questions and Activities Data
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
