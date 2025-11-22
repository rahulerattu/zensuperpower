// Welcome Page GSAP Animations - Clean and Modern
document.addEventListener('DOMContentLoaded', function() {
    // Initialize GSAP timeline
    const tl = gsap.timeline();
    
    // Animate title with scale and fade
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
    
    // Animate intelligence showcase icons with stagger
    tl.from('.intel-icon', {
        duration: 0.8,
        scale: 0,
        opacity: 0,
        rotation: 360,
        stagger: 0.1,
        ease: 'back.out(2)'
    }, '-=0.3');
    
    // Continuous floating animation for intelligence icons
    gsap.to('.intel-icon', {
        y: -10,
        duration: 2,
        ease: 'sine.inOut',
        yoyo: true,
        repeat: -1,
        stagger: {
            each: 0.2,
            from: 'random'
        }
    });
    
    // Animate floating particles
    tl.from('.particle', {
        duration: 1,
        scale: 0,
        opacity: 0,
        stagger: 0.15,
        ease: 'power2.out'
    }, '-=0.8');
    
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
    
    // Interactive hover effects for intelligence icons
    const intelIcons = document.querySelectorAll('.intel-icon');
    
    intelIcons.forEach(icon => {
        icon.addEventListener('mouseenter', function() {
            gsap.to(this, {
                scale: 1.2,
                rotation: 15,
                duration: 0.3,
                ease: 'back.out(2)'
            });
        });
        
        icon.addEventListener('mouseleave', function() {
            gsap.to(this, {
                scale: 1,
                rotation: 0,
                duration: 0.3,
                ease: 'back.out(2)'
            });
        });
        
        // Click animation
        icon.addEventListener('click', function() {
            gsap.to(this, {
                scale: 0.9,
                duration: 0.1,
                yoyo: true,
                repeat: 1,
                ease: 'power2.inOut'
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
            submitBtn.innerHTML = '<span>✨ Starting...</span><span class="btn-icon">⏳</span>';
            submitBtn.disabled = true;
            
            const response = await fetch('/api/start_test', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(formData)
            });
            
            if (response.ok) {
                // Success animation - radiate outward
                gsap.to('.intel-icon', {
                    scale: 2,
                    opacity: 0,
                    duration: 0.8,
                    stagger: {
                        each: 0.1,
                        from: 'center'
                    },
                    ease: 'power2.in'
                });
                
                gsap.to('.form-card', {
                    scale: 0,
                    opacity: 0,
                    duration: 0.5,
                    ease: 'back.in(2)'
                });
                
                gsap.to('.feature-card', {
                    y: 100,
                    opacity: 0,
                    duration: 0.5,
                    stagger: 0.1,
                    ease: 'power2.in'
                });
                
                // Transition to test page
                setTimeout(() => {
                    window.location.href = '/test';
                }, 1000);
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
    
    // Hover effects on form inputs with scale
    const inputs = document.querySelectorAll('.form-group input, .form-group select');
    
    inputs.forEach(input => {
        input.addEventListener('focus', function() {
            gsap.to(this.closest('.form-group'), {
                scale: 1.02,
                duration: 0.3,
                ease: 'power2.out'
            });
            
            gsap.to(this.closest('.form-group').querySelector('label'), {
                color: '#667eea',
                duration: 0.3
            });
        });
        
        input.addEventListener('blur', function() {
            gsap.to(this.closest('.form-group'), {
                scale: 1,
                duration: 0.3,
                ease: 'power2.out'
            });
            
            gsap.to(this.closest('.form-group').querySelector('label'), {
                color: '#2d3436',
                duration: 0.3
            });
        });
    });
    
    // Enhanced button hover effects
    submitBtn.addEventListener('mouseenter', function() {
        gsap.to(this, {
            scale: 1.05,
            boxShadow: '0 12px 40px rgba(102, 126, 234, 0.5)',
            duration: 0.3,
            ease: 'power2.out'
        });
        
        gsap.to(this.querySelector('.btn-icon'), {
            x: 5,
            rotation: 20,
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
            rotation: 0,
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
                scale: 1.3,
                rotation: 360,
                duration: 0.6,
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
                ease: 'power2.out'
            });
        });
    });
    
    // Particle continuous animation
    gsap.to('.particle', {
        y: -30,
        x: function(index) {
            return (index % 2 === 0 ? 20 : -20);
        },
        rotation: 360,
        duration: function() {
            return 5 + Math.random() * 3;
        },
        ease: 'sine.inOut',
        yoyo: true,
        repeat: -1,
        stagger: {
            each: 0.5,
            from: 'random'
        }
    });
    
    // Add glowing effect to title
    gsap.to('.main-title', {
        textShadow: '0 4px 30px rgba(255, 255, 255, 0.6), 0 0 50px rgba(102, 126, 234, 0.5)',
        duration: 2,
        ease: 'sine.inOut',
        yoyo: true,
        repeat: -1
    });
});
