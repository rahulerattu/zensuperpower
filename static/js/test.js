// Test Page Logic and Animations with Scroll Fix
const TEST_SEQUENCE = ['linguistic', 'logical', 'spatial', 'musical', 'kinesthetic', 'interpersonal', 'intrapersonal', 'naturalistic'];

let currentTestIndex = 0;
let currentTestData = null;
let currentAnswers = [];
let timerInterval = null;
let timeRemaining = 60;
let tapCount = 0;
let tapTestActive = false;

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
    
    tl.from('.power-collection', {
        scale: 0,
        opacity: 0,
        duration: 0.8,
        ease: 'back.out(2)'
    }, '-=0.3');
    
    // Animate power slots
    gsap.from('.power-slot', {
        scale: 0,
        opacity: 0,
        duration: 0.5,
        stagger: 0.1,
        ease: 'back.out(2)',
        delay: 0.5
    });
}

async function loadCurrentTest() {
    if (currentTestIndex >= TEST_SEQUENCE.length) {
        await finishAllTests();
        return;
    }
    
    // CRITICAL: Scroll to top of questions wrapper
    scrollToTop();
    
    const testType = TEST_SEQUENCE[currentTestIndex];
    
    try {
        const response = await fetch(`/api/get_test/${testType}`);
        currentTestData = await response.json();
        
        displayTest(currentTestData, testType);
    } catch (error) {
        console.error('Error loading test:', error);
    }
}

// SCROLL TO TOP FIX
function scrollToTop() {
    // Scroll page to top
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
    
    // Also scroll questions container to top
    const questionsWrapper = document.getElementById('questions-wrapper');
    if (questionsWrapper) {
        questionsWrapper.scrollTop = 0;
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
    
    // Update collected powers
    updateCollectedPowers();
    
    // Update power message
    const messages = [
        'Let\'s discover your first power! ✨',
        'Great start! Keep going! 🌟',
        'You\'re doing amazing! 💪',
        'Halfway there! 🚀',
        'Superb progress! ⭐',
        'Almost done! 🎯',
        'You\'re a star! 🎉',
        'Final challenge! 🏆'
    ];
    document.getElementById('power-message').textContent = messages[currentTestIndex];
    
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
    
    // Scroll to top after rendering
    setTimeout(scrollToTop, 100);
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
    
    card.appendChild(questionNumber);
    card.appendChild(questionText);
    
    // Handle different question types
    if (question.interactive && question.test_type === 'tapping') {
        const tapArea = createTapTest(index);
        card.appendChild(tapArea);
    } else {
        const optionsGrid = document.createElement('div');
        optionsGrid.className = 'options-grid';
        
        question.options.forEach((option, optIndex) => {
            const optionBtn = document.createElement('button');
            optionBtn.className = 'option-btn';
            optionBtn.textContent = option;
            optionBtn.onclick = () => selectOption(index, optIndex, optionBtn);
            
            optionsGrid.appendChild(optionBtn);
        });
        
        card.appendChild(optionsGrid);
    }
    
    // Add hint if available
    if (question.hint) {
        const hint = document.createElement('div');
        hint.className = 'question-hint';
        hint.textContent = `💡 Hint: ${question.hint}`;
        card.appendChild(hint);
    }
    
    return card;
}

function createTapTest(questionIndex) {
    const tapArea = document.createElement('div');
    tapArea.className = 'tap-test-area';
    tapArea.innerHTML = `
        <div>Click/Tap as fast as you can!</div>
        <div class="tap-counter" id="tap-counter-${questionIndex}">0</div>
        <div style="font-size: 0.5em; margin-top: 10px;">5 seconds</div>
    `;
    
    let localTapCount = 0;
    let testStarted = false;
    let testTimeout;
    
    tapArea.onclick = () => {
        if (!testStarted) {
            testStarted = true;
            localTapCount = 0;
            
            // Start 5-second test
            const startTime = Date.now();
            const interval = setInterval(() => {
                const elapsed = Date.now() - startTime;
                const remaining = Math.max(0, 5 - Math.floor(elapsed / 1000));
                tapArea.querySelector('div:last-child').textContent = `${remaining} seconds`;
            }, 100);
            
            testTimeout = setTimeout(() => {
                clearInterval(interval);
                tapTestActive = false;
                tapArea.style.cursor = 'not-allowed';
                tapArea.style.opacity = '0.7';
                
                // Score based on taps (20+ = best, 15-19 = good, 10-14 = average, <10 = needs practice)
                const score = localTapCount >= 20 ? 0 : localTapCount >= 15 ? 1 : localTapCount >= 10 ? 2 : 3;
                currentAnswers[questionIndex] = score;
                
                tapArea.innerHTML = `
                    <div>✅ Complete!</div>
                    <div class="tap-counter">${localTapCount} taps</div>
                    <div style="font-size: 0.5em; margin-top: 10px;">${localTapCount >= 20 ? 'Excellent!' : localTapCount >= 15 ? 'Great!' : localTapCount >= 10 ? 'Good!' : 'Keep practicing!'}</div>
                `;
            }, 5000);
        }
        
        if (testStarted && Date.now() - startTime < 5000) {
            localTapCount++;
            document.getElementById(`tap-counter-${questionIndex}`).textContent = localTapCount;
            
            // Visual feedback
            gsap.to(tapArea, {
                scale: 0.95,
                duration: 0.1,
                yoyo: true,
                repeat: 1
            });
        }
    };
    
    return tapArea;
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
    const allAnswered = currentAnswers.filter(a => a !== undefined).length === currentTestData.questions.length;
    if (allAnswered) {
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
    timerText.classList.remove('warning');
    timerCircle.classList.remove('warning');
    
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

function updateCollectedPowers() {
    const powerSlots = document.querySelectorAll('.power-slot');
    powerSlots.forEach((slot, index) => {
        if (index < currentTestIndex) {
            slot.classList.remove('empty');
            slot.classList.add('collected');
        }
    });
}

async function submitCurrentTest() {
    clearInterval(timerInterval);
    
    // Fill in missing answers with -1 (unanswered)
    for (let i = 0; i < currentTestData.questions.length; i++) {
        if (currentAnswers[i] === undefined) {
            currentAnswers[i] = -1;
        }
    }
    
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
            loadCurrentTest(); // This will auto-scroll to top
        }, 1500);
        
    } catch (error) {
        console.error('Error submitting test:', error);
        hideLoadingOverlay();
    }
}

function showFeedback(score, maxScore) {
    return new Promise(resolve => {
        const percentage = (score / maxScore) * 100;
        const message = percentage >= 75 ? '🌟 Excellent!' : 
                       percentage >= 50 ? '👍 Great Job!' : 
                       percentage >= 25 ? '💪 Good Effort!' :
                       '🎯 Keep Learning!';
        
        // Show score popup
        const scoreEl = document.createElement('div');
        scoreEl.style.cssText = `
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            background: white;
            padding: 40px 60px;
            border-radius: 30px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            z-index: 1001;
            text-align: center;
        `;
        scoreEl.innerHTML = `
            <div style="font-size: 3em; margin-bottom: 10px;">${message}</div>
            <div style="font-size: 2em; color: #667eea; font-weight: bold;">${score}/${maxScore}</div>
        `;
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
