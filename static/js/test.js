// Test Page Logic and Animations
const TEST_SEQUENCE = ['linguistic', 'logical', 'spatial', 'musical', 'kinesthetic', 'interpersonal', 'intrapersonal', 'naturalistic'];

let currentTestIndex = 0;
let currentTestData = null;
let currentAnswers = [];
let timerInterval = null;
let timeRemaining = 60;

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    initializeAnimations();
    loadCurrentTest();
});

function initializeAnimations() {
    // Animate page entrance
    const tl = gsap.timeline();
    
    tl.from('.test-header', {
        y: -100,
        opacity: 0,
        duration: 0.8,
        ease: 'power3.out'
    });
    
    tl.from('.progress-section', {
        y: -50,
        opacity: 0,
        duration: 0.6,
        ease: 'power2.out'
    }, '-=0.4');
    
    tl.from('.penguin-progress', {
        scale: 0,
        opacity: 0,
        duration: 0.8,
        ease: 'back.out(2)'
    }, '-=0.3');
    
    // Penguin bounce animation
    gsap.to('#penguin-avatar', {
        y: -10,
        duration: 1.5,
        ease: 'sine.inOut',
        yoyo: true,
        repeat: -1
    });
    
    // Power badge sparkle
    gsap.to('.power-badge', {
        scale: 1.1,
        rotation: 180,
        duration: 2,
        ease: 'sine.inOut',
        yoyo: true,
        repeat: -1
    });
}

async function loadCurrentTest() {
    if (currentTestIndex >= TEST_SEQUENCE.length) {
        await finishAllTests();
        return;
    }
    
    const testType = TEST_SEQUENCE[currentTestIndex];
    
    try {
        const response = await fetch(`/api/get_test/${testType}`);
        currentTestData = await response.json();
        
        displayTest(currentTestData, testType);
    } catch (error) {
        console.error('Error loading test:', error);
    }
}

function displayTest(testData, testType) {
    // Update header
    document.getElementById('test-icon').textContent = testData.icon;
    document.getElementById('test-title').textContent = testData.name;
    document.getElementById('test-description').textContent = testData.description;
    
    // Update progress
    const progress = (currentTestIndex / TEST_SEQUENCE.length) * 100;
    document.getElementById('progress-text').textContent = `Test ${currentTestIndex + 1} of ${TEST_SEQUENCE.length}`;
    document.getElementById('progress-percent').textContent = `${Math.round(progress)}%`;
    
    // Animate progress bar
    gsap.to('#progress-bar', {
        width: `${progress}%`,
        duration: 1,
        ease: 'power2.out'
    });
    
    // Update power badge
    document.getElementById('power-badge').querySelector('.badge-icon').textContent = testData.icon;
    
    // Update penguin message
    const messages = [
        'Hiusi is gaining power! ✨',
        'Amazing progress! 🌟',
        'You\'re doing great! 💪',
        'Keep it up! 🚀',
        'Superb! ⭐',
        'Brilliant! 🎯',
        'Fantastic! 🎉',
        'Almost there! 🏆'
    ];
    document.getElementById('penguin-message').textContent = messages[currentTestIndex];
    
    // Display questions
    currentAnswers = [];
    const container = document.getElementById('questions-container');
    container.innerHTML = '';
    
    testData.questions.forEach((question, index) => {
        const questionCard = createQuestionCard(question, index);
        container.appendChild(questionCard);
        
        // Animate question card entrance
        gsap.from(questionCard, {
            x: 100,
            opacity: 0,
            duration: 0.6,
            delay: index * 0.15,
            ease: 'power2.out'
        });
    });
    
    // Show next button
    const nextBtn = document.getElementById('btn-next');
    nextBtn.style.display = 'inline-flex';
    nextBtn.onclick = submitCurrentTest;
    
    // Start timer
    startTimer(testData.timer);
}

function createQuestionCard(question, index) {
    const card = document.createElement('div');
    card.className = 'question-card';
    
    const questionNumber = document.createElement('div');
    questionNumber.className = 'question-number';
    questionNumber.textContent = `Question ${index + 1}`;
    
    const questionText = document.createElement('div');
    questionText.className = 'question-text';
    questionText.textContent = question.question;
    
    const optionsGrid = document.createElement('div');
    optionsGrid.className = 'options-grid';
    
    question.options.forEach((option, optIndex) => {
        const optionBtn = document.createElement('button');
        optionBtn.className = 'option-btn';
        optionBtn.textContent = option;
        optionBtn.onclick = () => selectOption(index, optIndex, optionBtn);
        
        optionsGrid.appendChild(optionBtn);
    });
    
    card.appendChild(questionNumber);
    card.appendChild(questionText);
    card.appendChild(optionsGrid);
    
    return card;
}

function selectOption(questionIndex, optionIndex, button) {
    // Remove selection from other options in same question
    const questionCard = button.closest('.question-card');
    questionCard.querySelectorAll('.option-btn').forEach(btn => {
        btn.classList.remove('selected');
    });
    
    // Select this option
    button.classList.add('selected');
    currentAnswers[questionIndex] = optionIndex;
    
    // Animate selection
    gsap.to(button, {
        scale: 1.02,
        duration: 0.2,
        ease: 'back.out(2)'
    });
    
    // Check if all questions answered
    if (currentAnswers.filter(a => a !== undefined).length === currentTestData.questions.length) {
        const nextBtn = document.getElementById('btn-next');
        gsap.to(nextBtn, {
            scale: 1.05,
            duration: 0.3,
            yoyo: true,
            repeat: 1
        });
    }
}

function startTimer(seconds) {
    timeRemaining = seconds;
    const timerText = document.getElementById('timer');
    const timerCircle = document.querySelector('.timer-circle');
    const circumference = 220;
    
    timerText.textContent = timeRemaining;
    timerCircle.style.strokeDashoffset = 0;
    
    clearInterval(timerInterval);
    timerInterval = setInterval(() => {
        timeRemaining--;
        timerText.textContent = timeRemaining;
        
        // Update circle
        const offset = (timeRemaining / seconds) * circumference;
        timerCircle.style.strokeDashoffset = circumference - offset;
        
        // Warning state
        if (timeRemaining <= 10) {
            timerText.classList.add('warning');
            timerCircle.classList.add('warning');
            
            // Pulse animation
            gsap.to('.timer-container', {
                scale: 1.1,
                duration: 0.5,
                yoyo: true,
                repeat: 1
            });
        }
        
        if (timeRemaining <= 0) {
            clearInterval(timerInterval);
            submitCurrentTest();
        }
    }, 1000);
}

async function submitCurrentTest() {
    clearInterval(timerInterval);
    
    // Show loading overlay
    showLoadingOverlay();
    
    const testType = TEST_SEQUENCE[currentTestIndex];
    
    try {
        const response = await fetch('/api/submit_answer', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                test_type: testType,
                answers: currentAnswers
            })
        });
        
        const result = await response.json();
        
        // Show feedback animation
        await showFeedback(result.score, result.max_score);
        
        // Move to next test
        currentTestIndex++;
        
        setTimeout(() => {
            hideLoadingOverlay();
            loadCurrentTest();
        }, 2000);
        
    } catch (error) {
        console.error('Error submitting test:', error);
        hideLoadingOverlay();
    }
}

function showFeedback(score, maxScore) {
    return new Promise(resolve => {
        const percentage = (score / maxScore) * 100;
        const message = percentage >= 66 ? '🌟 Excellent!' : 
                       percentage >= 33 ? '👍 Good Job!' : 
                       '💪 Keep Learning!';
        
        // Animate penguin celebration
        gsap.to('#penguin-avatar', {
            scale: 1.3,
            rotation: 360,
            duration: 1,
            ease: 'back.out(2)',
            onComplete: () => {
                gsap.to('#penguin-avatar', {
                    scale: 1,
                    rotation: 0,
                    duration: 0.5
                });
            }
        });
        
        // Show score
        const scoreEl = document.createElement('div');
        scoreEl.style.cssText = `
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            font-size: 3em;
            font-weight: bold;
            color: white;
            text-shadow: 0 4px 20px rgba(0,0,0,0.5);
            z-index: 1000;
        `;
        scoreEl.textContent = message;
        document.body.appendChild(scoreEl);
        
        gsap.from(scoreEl, {
            scale: 0,
            opacity: 0,
            duration: 0.5,
            ease: 'back.out(2)'
        });
        
        setTimeout(() => {
            gsap.to(scoreEl, {
                scale: 0,
                opacity: 0,
                duration: 0.3,
                onComplete: () => {
                    scoreEl.remove();
                    resolve();
                }
            });
        }, 1500);
    });
}

function showLoadingOverlay() {
    const overlay = document.getElementById('loading-overlay');
    overlay.classList.add('active');
    
    gsap.to('.loading-penguin', {
        y: -20,
        duration: 0.8,
        ease: 'sine.inOut',
        yoyo: true,
        repeat: -1
    });
}

function hideLoadingOverlay() {
    const overlay = document.getElementById('loading-overlay');
    overlay.classList.remove('active');
}

async function finishAllTests() {
    showLoadingOverlay();
    
    try {
        const response = await fetch('/api/finish_test', {
            method: 'POST'
        });
        
        if (response.ok) {
            // Celebration animation
            gsap.to('.test-container', {
                scale: 0,
                opacity: 0,
                duration: 0.8,
                ease: 'back.in(2)',
                onComplete: () => {
                    window.location.href = '/results';
                }
            });
        }
    } catch (error) {
        console.error('Error finishing test:', error);
        hideLoadingOverlay();
    }
}
