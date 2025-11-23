# 🐧 Zen - Know Your Superpower in 10 Minutes

An interactive web application that helps students and young professionals discover their unique strengths through Howard Gardner's Multiple Intelligences theory, featuring the adorable penguin mascot Hiusi!

## ✨ Features

- **8 Multiple Intelligence Tests** based on Howard Gardner's theory
- **Interactive & Engaging** with beautiful GSAP animations
- **Timed Challenges** - 60-90 seconds per test
- **Real-time Progress Tracking** with animated progress bars
- **Personalized Results** showing your unique strengths
- **Adorable Penguin Mascot** (Hiusi) that gains superpowers
- **Celebration Animations** with confetti and achievements
- **Responsive Design** works on all devices

## 🎯 Intelligence Types Tested

1. 📚 **Linguistic** - Word Wizard
2. 🧮 **Logical-Mathematical** - Logic Master
3. 🎨 **Spatial** - Vision Virtuoso
4. 🎵 **Musical** - Melody Maestro
5. ⚽ **Kinesthetic** - Motion Champion
6. 👥 **Interpersonal** - Social Star
7. 🧘 **Intrapersonal** - Self-Sage
8. 🌿 **Naturalistic** - Nature Navigator

## 📁 Project Structure

```
zen-superpower-app/
├── app.py                      # Main Flask application
├── models.py                   # Database models and test data
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── templates/
│   ├── index.html             # Welcome page
│   ├── test.html              # Test interface
│   └── results.html           # Results page
├── static/
│   ├── css/
│   │   ├── style.css          # Main styles
│   │   ├── test.css           # Test page styles
│   │   └── results.css        # Results page styles
│   └── js/
│       ├── welcome.js         # Welcome page animations
│       ├── test.js            # Test logic and animations
│       └── results.js         # Results page animations
└── zen_test.db                # SQLite database (auto-created)
```

## 🚀 Local Development Setup

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Installation Steps

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd zen-superpower-app
```

2. **Create a virtual environment**
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
python app.py
```

5. **Open your browser**
Navigate to `http://localhost:5000`

## 🌐 Deploy to Render

### Method 1: Using GitHub (Recommended)

1. **Push code to GitHub**
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin <your-github-repo-url>
git push -u origin main
```

2. **Connect to Render**
- Go to [Render Dashboard](https://dashboard.render.com/)
- Click "New +" → "Web Service"
- Connect your GitHub repository
- Fill in the details:
  - **Name**: zen-superpower-app
  - **Environment**: Python 3
  - **Build Command**: `pip install -r requirements.txt`
  - **Start Command**: `gunicorn app:app`

3. **Deploy**
- Click "Create Web Service"
- Wait for deployment (2-3 minutes)
- Your app will be live at `https://zen-superpower-app.onrender.com`

### Method 2: Using render.yaml

Create a `render.yaml` file in your project root:

```yaml
services:
  - type: web
    name: zen-superpower-app
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: gunicorn app:app
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
```

Then follow the same GitHub deployment steps.

## 🎨 Customization

### Adding New Questions

Edit `models.py` and add questions to the `TEST_DATA` dictionary:

```python
"linguistic": {
    "questions": [
        {
            "type": "your_type",
            "question": "Your question here?",
            "options": ["Option 1", "Option 2", "Option 3", "Option 4"],
            "correct": 0  # Index of correct answer
        }
    ]
}
```

### Changing Colors

Edit CSS variables in `static/css/style.css`:

```css
:root {
    --primary-color: #667eea;
    --secondary-color: #764ba2;
    --accent-color: #f5576c;
}
```

### Modifying Timer Duration

In `models.py`, change the `timer` value for each test:

```python
"linguistic": {
    "timer": 60,  # Change to desired seconds
    ...
}
```

## 🗄️ Database

The app uses SQLite for data storage. The database file `zen_test.db` is automatically created on first run.

### Viewing Results

You can access the database using any SQLite viewer or through Python:

```python
from app import app, db, TestResult

with app.app_context():
    results = TestResult.query.all()
    for result in results:
        print(f"{result.name}: {result.total_score}")
```

## 🎭 Technologies Used

- **Backend**: Flask (Python web framework)
- **Database**: SQLAlchemy with SQLite
- **Frontend**: HTML5, CSS3, JavaScript
- **Animations**: GSAP 3.12.2
- **Deployment**: Gunicorn, Render

## 📱 Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge
- Mobile browsers (iOS Safari, Chrome Mobile)

## 🐛 Troubleshooting

### Database Issues
```bash
# Delete existing database and recreate
rm zen_test.db
python app.py
```

### Port Already in Use
```bash
# Change port in app.py
app.run(port=5001)  # Use different port
```

### Module Not Found
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 👏 Credits

- **Howard Gardner** - Multiple Intelligences Theory
- **GSAP** - Animation library
- **Flask** - Python web framework

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

Made with ❤️ and 🐧 Hiusi

Discover your superpowers today! 🌟
