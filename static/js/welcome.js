// Welcome Page GSAP Animations
document.addEventListener('DOMContentLoaded', function() {
    // Initialize GSAP timeline
    const tl = gsap.timeline();
    
    // Animate title
    tl.from('.main-title', {
        duration: 1,
        y: -100,
        opacity: 0,
        scale: 0.5,
        ease: 'elastic.out(1, 0.5)',
    });
    
    // Animate subtitle
    tl.from('.subtitle', {
        duration: 0.8,
        y: -50,
        opacity: 0,
        ease: 'power3.out'
    }, '-=0.5');
    
    // Animate penguin with bounce
    tl.from('.penguin-container', {
        duration: 1.2,
        y: 200,
        opacity: 0,
        scale: 0,
        ease: 'bounce.out'
    }, '-=0.3');
    
    // Add continuous bounce to penguin
    gsap.to('.penguin-container', {
        y: -15,
        duration: 1.5,
        ease: 'power1.inOut',
        yoyo: true,
        repeat: -1
    });
    
    // Animate penguin name
    tl.from('.penguin-name', {
        duration: 0.6,
        scale: 0,
        opacity: 0,
        ease: 'back.out(2)'
    }, '-=0.5');
    
    // Animate floating icons with stagger
    tl.from('.float-icon', {
        duration: 1,
        scale: 0,
        opacity: 0,
        stagger: 0.1,
        ease: 'power2.out'
    }, '-=0.8');
    
    // Continuous floating animation for icons
    gsap.to('.float-icon', {
        y: -20,
        duration: function() {
            return 2 + Math.random() * 2;
        },
        ease: 'sine.inOut',
        yoyo: true,
        repeat: -1,
        stagger: {
            each: 0.2,
            from: 'random'
        }
    });
    
    // Rotate icons slowly
    gsap.to('.float-icon', {
        rotation: 360,
        duration: 10,
        ease: 'none',
        repeat: -1,
        stagger: {
            each: 0.5,
            from: 'random'
        }
    });
    
    // Animate form card
    tl.from('.form-card', {
        duration: 1,
        y: 100,
        opacity: 0,
        scale: 0.9,
        ease: 'power3.out'
    }, '-=0.8');
    
    // Animate form elements
    tl.from('.form-card h2, .form-subtitle', {
        duration: 0.6,
        y: 20,
        opacity: 0,
        stagger: 0.15,
        ease: 'power2.out'
    }, '-=0.5');
    
    tl.from('.form-group', {
        duration: 0.5,
        x: -30,
        opacity: 0,
        stagger: 0.1,
        ease: 'power2.out'
    }, '-=0.3');
    
    // Animate features
    tl.from('.feature-card', {
        duration: 0.8,
        y: 50,
        opacity: 0,
        scale: 0.8,
        stagger: 0.2,
        ease: 'back.out(1.7)'
    }, '-=0.5');
    
    // Eyes follow cursor
    const eyes = document.querySelectorAll('.pupil');
    
    document.addEventListener('mousemove', function(e) {
        const mouseX = e.clientX;
        const mouseY = e.clientY;
        
        eyes.forEach(pupil => {
            const eye = pupil.parentElement;
            const eyeRect = eye.getBoundingClientRect();
            const eyeX = eyeRect.left + eyeRect.width / 2;
            const eyeY = eyeRect.top + eyeRect.height / 2;
            
            const angle = Math.atan2(mouseY - eyeY, mouseX - eyeX);
            const distance = Math.min(5, Math.hypot(mouseX - eyeX, mouseY - eyeY) / 100);
            
            const pupilX = Math.cos(angle) * distance;
            const pupilY = Math.sin(angle) * distance;
            
            gsap.to(pupil, {
                x: pupilX,
                y: pupilY,
                duration: 0.3,
                ease: 'power2.out'
            });
        });
    });
    
    // Form submission with animation
    const form = document.getElementById('user-form');
    const submitBtn = form.querySelector('.btn-primary');
    
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        // Animate button
        gsap.to(submitBtn, {
            scale: 0.95,
            duration: 0.1,
            yoyo: true,
            repeat: 1
        });
        
        const formData = {
            name: document.getElementById('name').value,
            age: parseInt(document.getElementById('age').value),
            gender: document.getElementById('gender').value,
            email: document.getElementById('email').value
        };
        
        try {
            // Show loading state
            submitBtn.innerHTML = '<span>Loading...</span><span class="btn-icon">⏳</span>';
            submitBtn.disabled = true;
            
            const response = await fetch('/api/start_test', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(formData)
            });
            
            if (response.ok) {
                // Success animation
                gsap.to('.form-card', {
                    scale: 0,
                    opacity: 0,
                    duration: 0.5,
                    ease: 'back.in(2)'
                });
                
                gsap.to('.penguin-container', {
                    y: -500,
                    duration: 1,
                    ease: 'power2.in'
                });
                
                // Transition to test page
                setTimeout(() => {
                    window.location.href = '/test';
                }, 800);
            }
        } catch (error) {
            console.error('Error:', error);
            submitBtn.innerHTML = '<span>Try Again</span><span class="btn-icon">🔄</span>';
            submitBtn.disabled = false;
            
            // Shake animation on error
            gsap.to('.form-card', {
                x: -10,
                duration: 0.1,
                yoyo: true,
                repeat: 5,
                ease: 'power2.inOut'
            });
        }
    });
    
    // Hover effects on form inputs
    const inputs = document.querySelectorAll('.form-group input, .form-group select');
    
    inputs.forEach(input => {
        input.addEventListener('focus', function() {
            gsap.to(this.closest('.form-group'), {
                scale: 1.02,
                duration: 0.3,
                ease: 'power2.out'
            });
        });
        
        input.addEventListener('blur', function() {
            gsap.to(this.closest('.form-group'), {
                scale: 1,
                duration: 0.3,
                ease: 'power2.out'
            });
        });
    });
    
    // Button hover effects
    submitBtn.addEventListener('mouseenter', function() {
        gsap.to(this, {
            scale: 1.05,
            boxShadow: '0 8px 30px rgba(102, 126, 234, 0.4)',
            duration: 0.3,
            ease: 'power2.out'
        });
        
        gsap.to(this.querySelector('.btn-icon'), {
            x: 5,
            duration: 0.3,
            ease: 'power2.out'
        });
    });
    
    submitBtn.addEventListener('mouseleave', function() {
        gsap.to(this, {
            scale: 1,
            boxShadow: '0 4px 16px rgba(0, 0, 0, 0.15)',
            duration: 0.3,
            ease: 'power2.out'
        });
        
        gsap.to(this.querySelector('.btn-icon'), {
            x: 0,
            duration: 0.3,
            ease: 'power2.out'
        });
    });
    
    // Feature cards hover animation
    const featureCards = document.querySelectorAll('.feature-card');
    
    featureCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            gsap.to(this, {
                y: -10,
                scale: 1.05,
                duration: 0.3,
                ease: 'power2.out'
            });
            
            gsap.to(this.querySelector('.feature-icon'), {
                scale: 1.2,
                rotation: 10,
                duration: 0.3,
                ease: 'back.out(2)'
            });
        });
        
        card.addEventListener('mouseleave', function() {
            gsap.to(this, {
                y: 0,
                scale: 1,
                duration: 0.3,
                ease: 'power2.out'
            });
            
            gsap.to(this.querySelector('.feature-icon'), {
                scale: 1,
                rotation: 0,
                duration: 0.3,
                ease: 'back.out(2)'
            });
        });
    });
    
    // Animate wings slightly
    gsap.to('.left-wing', {
        rotation: -20,
        transformOrigin: 'right center',
        duration: 2,
        ease: 'sine.inOut',
        yoyo: true,
        repeat: -1
    });
    
    gsap.to('.right-wing', {
        rotation: 20,
        transformOrigin: 'left center',
        duration: 2,
        ease: 'sine.inOut',
        yoyo: true,
        repeat: -1
    });
});
