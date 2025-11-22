// Results Page Animations and Logic
const INTELLIGENCE_DATA = {
    linguistic: { name: 'Word Wizard', icon: '📚', color: '#FF6B6B', description: 'Strong in language, reading, and writing' },
    logical: { name: 'Logic Master', icon: '🧮', color: '#4ECDC4', description: 'Excellent at problem-solving and patterns' },
    spatial: { name: 'Vision Virtuoso', icon: '🎨', color: '#95E1D3', description: 'Great visual and spatial awareness' },
    musical: { name: 'Melody Maestro', icon: '🎵', color: '#F38181', description: 'Natural sense of rhythm and melody' },
    kinesthetic: { name: 'Motion Champion', icon: '⚽', color: '#AA96DA', description: 'Excels in physical activities' },
    interpersonal: { name: 'Social Star', icon: '👥', color: '#FCBAD3', description: 'Exceptional people skills' },
    intrapersonal: { name: 'Self-Sage', icon: '🧘', color: '#A8E6CF', description: 'Deep self-awareness and reflection' },
    naturalistic: { name: 'Nature Navigator', icon: '🌿', color: '#82C4C3', description: 'Connected with nature and patterns' }
};

document.addEventListener('DOMContentLoaded', function() {
    loadResults();
    initializeConfetti();
    initializeAnimations();
});

function initializeAnimations() {
    // Entrance animations
    const tl = gsap.timeline();
    
    tl.from('.results-title', {
        scale: 0,
        rotation: -180,
        opacity: 0,
        duration: 1,
        ease: 'back.out(2)'
    });
    
    tl.from('.results-subtitle', {
        y: -50,
        opacity: 0,
        duration: 0.6,
        ease: 'power2.out'
    }, '-=0.5');
    
    tl.from('.penguin-super', {
        scale: 0,
        rotation: 720,
        opacity: 0,
        duration: 1.2,
        ease: 'back.out(1.5)'
    }, '-=0.3');
    
    // Continuous animations
    gsap.to('.penguin-super', {
        y: -15,
        duration: 2,
        ease: 'sine.inOut',
        yoyo: true,
        repeat: -1
    });
    
    gsap.to('.power-aura', {
        scale: 1.3,
        opacity: 0.8,
        duration: 2,
        ease: 'sine.inOut',
        yoyo: true,
        repeat: -1
    });
    
    gsap.to('.cape', {
        rotation: -3,
        transformOrigin: 'top center',
        duration: 1.5,
        ease: 'sine.inOut',
        yoyo: true,
        repeat: -1
    });
}

async function loadResults() {
    try {
        const response = await fetch('/api/finish_test', {
            method: 'POST'
        });
        
        const data = await response.json();
        displayResults(data);
    } catch (error) {
        console.error('Error loading results:', error);
        // Use mock data for display
        displayResults({
            user_data: { name: 'User' },
            scores: {
                linguistic: 2,
                logical: 3,
                spatial: 2,
                musical: 1,
                kinesthetic: 3,
                interpersonal: 3,
                intrapersonal: 2,
                naturalistic: 2
            },
            total_score: 18,
            max_total: 24
        });
    }
}

function displayResults(data) {
    // Update user name
    document.getElementById('user-name').textContent = `Amazing Job, ${data.user_data.name}! 🎊`;
    
    // Animate total score
    animateScore(data.total_score, data.max_total);
    
    // Display star rating
    displayStarRating(data.total_score, data.max_total);
    
    // Display superpowers
    displaySuperpowers(data.scores);
    
    // Display top strengths
    displayTopStrengths(data.scores);
    
    // Trigger confetti
    setTimeout(() => {
        launchConfetti();
    }, 500);
}

function animateScore(score, maxScore) {
    const scoreEl = document.getElementById('total-score');
    document.getElementById('max-score').textContent = maxScore;
    
    gsap.from('.total-score', {
        scale: 0,
        opacity: 0,
        duration: 0.8,
        delay: 0.5,
        ease: 'back.out(2)'
    });
    
    // Count up animation
    let currentScore = 0;
    const duration = 2000;
    const startTime = Date.now();
    
    function updateScore() {
        const elapsed = Date.now() - startTime;
        const progress = Math.min(elapsed / duration, 1);
        currentScore = Math.floor(progress * score);
        scoreEl.textContent = currentScore;
        
        if (progress < 1) {
            requestAnimationFrame(updateScore);
        } else {
            scoreEl.textContent = score;
            // Bounce effect at end
            gsap.to(scoreEl, {
                scale: 1.2,
                duration: 0.3,
                yoyo: true,
                repeat: 1,
                ease: 'power2.out'
            });
        }
    }
    
    updateScore();
}

function displayStarRating(score, maxScore) {
    const percentage = (score / maxScore) * 100;
    const starCount = Math.ceil(percentage / 20); // 1-5 stars
    const stars = '⭐'.repeat(Math.max(1, starCount));
    
    const starRating = document.getElementById('star-rating');
    starRating.textContent = stars;
    
    gsap.from('.star-rating', {
        scale: 0,
        opacity: 0,
        duration: 0.8,
        delay: 2,
        ease: 'back.out(3)',
        stagger: 0.1
    });
}

function displaySuperpowers(scores) {
    const grid = document.getElementById('superpowers-grid');
    grid.innerHTML = '';
    
    Object.keys(scores).forEach((key, index) => {
        const score = scores[key];
        const maxScore = 3;
        const percentage = (score / maxScore) * 100;
        const intel = INTELLIGENCE_DATA[key];
        
        const card = document.createElement('div');
        card.className = 'superpower-card';
        card.style.setProperty('--card-color', intel.color);
        
        card.innerHTML = `
            <span class="superpower-icon">${intel.icon}</span>
            <div class="superpower-name">${intel.name}</div>
            <div class="superpower-score-container">
                <div class="superpower-score">${score}/${maxScore}</div>
            </div>
            <div class="score-bar">
                <div class="score-fill" data-width="${percentage}%"></div>
            </div>
        `;
        
        grid.appendChild(card);
        
        // Animate card entrance
        gsap.from(card, {
            y: 100,
            opacity: 0,
            scale: 0.8,
            duration: 0.6,
            delay: 0.8 + (index * 0.1),
            ease: 'back.out(2)',
            onComplete: () => {
                // Animate score bar
                const scoreFill = card.querySelector('.score-fill');
                gsap.to(scoreFill, {
                    width: percentage + '%',
                    duration: 1,
                    ease: 'power2.out'
                });
            }
        });
        
        // Hover animation
        card.addEventListener('mouseenter', function() {
            gsap.to(this, {
                y: -15,
                scale: 1.05,
                duration: 0.3,
                ease: 'power2.out'
            });
        });
        
        card.addEventListener('mouseleave', function() {
            gsap.to(this, {
                y: 0,
                scale: 1,
                duration: 0.3,
                ease: 'power2.out'
            });
        });
    });
}

function displayTopStrengths(scores) {
    // Sort scores and get top 3
    const sortedScores = Object.entries(scores)
        .sort((a, b) => b[1] - a[1])
        .slice(0, 3);
    
    const container = document.getElementById('top-strengths');
    container.innerHTML = '';
    
    sortedScores.forEach(([key, score], index) => {
        const intel = INTELLIGENCE_DATA[key];
        const rank = index + 1;
        const medal = ['🥇', '🥈', '🥉'][index];
        
        const card = document.createElement('div');
        card.className = 'insight-card';
        
        card.innerHTML = `
            <div class="insight-rank">${medal}</div>
            <div class="insight-icon">${intel.icon}</div>
            <h3 class="insight-title">${intel.name}</h3>
            <p class="insight-description">${intel.description}</p>
            <div class="insight-score">${score}/3</div>
        `;
        
        container.appendChild(card);
        
        // Animate card entrance
        gsap.from(card, {
            x: -100,
            opacity: 0,
            duration: 0.8,
            delay: 2 + (index * 0.2),
            ease: 'power3.out'
        });
    });
}

function initializeConfetti() {
    const canvas = document.getElementById('confetti-canvas');
    const ctx = canvas.getContext('2d');
    
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
    
    window.addEventListener('resize', () => {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    });
}

function launchConfetti() {
    const canvas = document.getElementById('confetti-canvas');
    const ctx = canvas.getContext('2d');
    
    const colors = ['#FF6B6B', '#4ECDC4', '#95E1D3', '#F38181', '#AA96DA', '#FCBAD3', '#A8E6CF', '#FFD93D'];
    const particles = [];
    
    class Confetti {
        constructor() {
            this.x = Math.random() * canvas.width;
            this.y = -20;
            this.size = Math.random() * 8 + 4;
            this.speedY = Math.random() * 3 + 2;
            this.speedX = Math.random() * 2 - 1;
            this.color = colors[Math.floor(Math.random() * colors.length)];
            this.rotation = Math.random() * 360;
            this.rotationSpeed = Math.random() * 10 - 5;
        }
        
        update() {
            this.y += this.speedY;
            this.x += this.speedX;
            this.rotation += this.rotationSpeed;
            
            if (this.y > canvas.height) {
                this.y = -20;
                this.x = Math.random() * canvas.width;
            }
        }
        
        draw() {
            ctx.save();
            ctx.translate(this.x, this.y);
            ctx.rotate(this.rotation * Math.PI / 180);
            ctx.fillStyle = this.color;
            ctx.fillRect(-this.size / 2, -this.size / 2, this.size, this.size);
            ctx.restore();
        }
    }
    
    // Create confetti
    for (let i = 0; i < 150; i++) {
        particles.push(new Confetti());
    }
    
    function animate() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        
        particles.forEach(particle => {
            particle.update();
            particle.draw();
        });
        
        requestAnimationFrame(animate);
    }
    
    animate();
    
    // Stop after 10 seconds
    setTimeout(() => {
        particles.length = 0;
        ctx.clearRect(0, 0, canvas.width, canvas.height);
    }, 10000);
}

function shareResults() {
    const text = `I just discovered my superpowers with Zen! 🌟 Take the test and find yours!`;
    
    if (navigator.share) {
        navigator.share({
            title: 'Zen - Know Your Superpower',
            text: text,
            url: window.location.origin
        }).catch(err => console.log('Share cancelled'));
    } else {
        // Fallback: copy to clipboard
        navigator.clipboard.writeText(text + ' ' + window.location.origin)
            .then(() => {
                alert('Link copied to clipboard! Share with your friends! 🎉');
            });
    }
}

// Button animations
document.querySelectorAll('.btn-primary, .btn-secondary').forEach(btn => {
    btn.addEventListener('mouseenter', function() {
        gsap.to(this, {
            scale: 1.05,
            duration: 0.3,
            ease: 'power2.out'
        });
    });
    
    btn.addEventListener('mouseleave', function() {
        gsap.to(this, {
            scale: 1,
            duration: 0.3,
            ease: 'power2.out'
        });
    });
});
