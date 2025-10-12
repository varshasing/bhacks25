<template>
  <div class="landing-page" :class="{ launching: isLaunching }">
    <!-- Particle Background -->
    <div class="particles-container">
      <div v-for="i in 50" :key="i" class="particle" :style="getParticleStyle(i)"></div>
    </div>
    
    <!-- Hero Section with Rocket Animation -->
    <section class="hero" :class="{ launching: isLaunching }">
      <div class="hero-content" ref="heroContent">
        <h1 class="hero-title">
          <span class="title-main">LaunchPad</span>
          <span class="title-tagline">Jump Start Your Career</span>
        </h1>
        <p class="hero-description">
          No matter where you are in your journey, LaunchPad helps you build the perfect resume to reach new heights.
        </p>
        <button class="cta-button" @click="navigateToBuilder" :disabled="isLaunching">
          <span>Start Building</span>
          <svg class="arrow-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor">
            <path d="M5 12h14M12 5l7 7-7 7" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </button>
      </div>

      <!-- Animated Rocket Scene -->
      <div class="rocket-scene" :class="{ launching: isLaunching }" ref="rocketScene">
        <div class="launch-pad">
          <div class="platform">
            <div class="platform-detail"></div>
            <div class="platform-detail"></div>
            <div class="platform-detail"></div>
          </div>
          <div class="tower tower-left">
            <div class="tower-light"></div>
          </div>
          <div class="tower tower-right">
            <div class="tower-light"></div>
          </div>
        </div>

        <div class="rocket" :class="{ launching: isLaunching }" ref="rocket">
          <!-- Rocket Body -->
          <div class="rocket-body">
            <!-- Top Cone -->
            <div class="rocket-cone"></div>
            
            <!-- Main Body -->
            <div class="rocket-middle">
              <!-- Windows -->
              <div class="rocket-window"></div>
              <div class="rocket-window"></div>
              <div class="rocket-window"></div>
              
              <!-- Red Stripe -->
              <div class="rocket-band"></div>
            </div>
            
            <!-- Fins -->
            <div class="rocket-fin left-fin"></div>
            <div class="rocket-fin right-fin"></div>
          </div>
          
          <!-- Flames -->
          <div class="rocket-flames" :class="{ active: isLaunching }">
            <div class="flame-layer flame-outer"></div>
            <div class="flame-layer flame-middle"></div>
            <div class="flame-layer flame-inner"></div>
          </div>
        </div>
      </div>
    </section>

    <!-- Features Section -->
    <section class="features">
      <h2 class="section-title">Why Choose LaunchPad?</h2>
      <div class="features-grid">
        <div class="feature-card">
          <div class="feature-icon">✨</div>
          <h3>Clean & Professional</h3>
          <p>A polished format that makes you stand out from the crowd</p>
        </div>
        <div class="feature-card">
          <div class="feature-icon">⚡</div>
          <h3>Lightning Fast</h3>
          <p>Build your resume in minutes, not hours</p>
        </div>
        <div class="feature-card">
          <div class="feature-icon">🎯</div>
          <h3>ATS-Optimized</h3>
          <p>Format designed to pass applicant tracking systems</p>
        </div>
        <div class="feature-card">
          <div class="feature-icon">🚀</div>
          <h3>Career Ready</h3>
          <p>Launch your career with confidence</p>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const isLaunching = ref(false)
const heroContent = ref(null)
const rocketScene = ref(null)
const rocket = ref(null)

// Generate random particle styles for dynamic star field
function getParticleStyle(index) {
  const size = Math.random() * 3 + 1
  const duration = Math.random() * 3 + 2
  const delay = Math.random() * 3
  
  return {
    width: `${size}px`,
    height: `${size}px`,
    left: `${Math.random() * 100}%`,
    top: `${Math.random() * 100}%`,
    animationDuration: `${duration}s`,
    animationDelay: `${delay}s`,
    opacity: Math.random() * 0.5 + 0.3
  }
}

function navigateToBuilder() {
  if (isLaunching.value) return // Prevent multiple clicks
  isLaunching.value = true
  
  // Add screen shake effect
  if (rocketScene.value) {
    rocketScene.value.classList.add('shake-animation')
  }
  
  // Navigate after the rocket launches
  setTimeout(() => {
    router.push('/builder')
  }, 2000) // Reduced timing since no smoke transition
}

// Enhanced entrance animations
onMounted(() => {
  // Fade in hero content
  if (heroContent.value) {
    setTimeout(() => {
      heroContent.value.style.opacity = '1'
      heroContent.value.style.transform = 'translateX(0)'
    }, 100)
  }
})

</script>

<style scoped>
* {
  box-sizing: border-box;
}

.landing-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  overflow-x: hidden;
  position: relative;
  transition: transform 2s cubic-bezier(0.34, 1.56, 0.64, 1);
  transform-style: preserve-3d;
}

.landing-page.launching {
  transform: translateY(-10%);
}

/* Particle Background */
.particles-container {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 1;
}

.particle {
  position: absolute;
  background: white;
  border-radius: 50%;
  box-shadow: 0 0 10px rgba(255, 255, 255, 0.8);
  animation: twinkle-particle 2s ease-in-out infinite;
}

@keyframes twinkle-particle {
  0%, 100% {
    opacity: var(--particle-opacity, 0.5);
    transform: scale(1);
  }
  50% {
    opacity: 1;
    transform: scale(1.3);
  }
}

/* Hero Section */
.hero {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 80px 10%;
  position: relative;
  gap: 60px;
  z-index: 2;
  transition: transform 2s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.hero.launching {
  transform: translateY(-15%);
}

.hero-content {
  flex: 1;
  max-width: 600px;
  z-index: 10;
  opacity: 0;
  transform: translateX(-50px);
  transition: all 1s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.hero.launching .hero-content {
  opacity: 0;
  transform: translateX(-100px);
}

.hero-title {
  margin: 0 0 30px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.title-main {
  font-size: 5rem;
  font-weight: 900;
  color: white;
  text-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
  letter-spacing: -2px;
  line-height: 1;
}

.title-tagline {
  font-size: 1.8rem;
  font-weight: 400;
  color: rgba(255, 255, 255, 0.9);
  font-style: italic;
}

.hero-description {
  font-size: 1.3rem;
  line-height: 1.8;
  color: rgba(255, 255, 255, 0.95);
  margin-bottom: 40px;
  max-width: 500px;
}

.cta-button {
  background: white;
  color: #667eea;
  border: none;
  padding: 18px 40px;
  font-size: 1.2rem;
  font-weight: 700;
  border-radius: 50px;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 12px;
  transition: all 0.3s ease;
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2);
}

.cta-button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.cta-button:not(:disabled):hover {
  transform: translateY(-3px);
  box-shadow: 0 12px 35px rgba(0, 0, 0, 0.3);
  background: #f8f8f8;
}

.arrow-icon {
  width: 24px;
  height: 24px;
  transition: transform 0.3s ease;
}

.cta-button:hover .arrow-icon {
  transform: translateX(5px);
}

/* Rocket Scene */
.rocket-scene {
  flex: 1;
  position: relative;
  height: 600px;
  display: flex;
  align-items: flex-end;
  justify-content: center;
  perspective: 1000px;
  transition: transform 2s cubic-bezier(0.34, 1.56, 0.64, 1);
  transform-origin: center center;
}

.rocket-scene.launching {
  transform: scale(1.15) translateY(-8%);
}

.rocket-scene.shake-animation {
  animation: screenShake 0.5s ease-in-out;
}

@keyframes screenShake {
  0%, 100% { transform: translate(0, 0) rotate(0deg); }
  10% { transform: translate(-3px, 2px) rotate(-0.5deg); }
  20% { transform: translate(3px, -2px) rotate(0.5deg); }
  30% { transform: translate(-2px, 3px) rotate(-0.3deg); }
  40% { transform: translate(2px, -3px) rotate(0.3deg); }
  50% { transform: translate(-3px, 2px) rotate(-0.4deg); }
  60% { transform: translate(3px, -2px) rotate(0.4deg); }
  70% { transform: translate(-2px, 3px) rotate(-0.2deg); }
  80% { transform: translate(2px, -3px) rotate(0.2deg); }
  90% { transform: translate(-1px, 1px) rotate(-0.1deg); }
}

/* Launch Pad */
.launch-pad {
  position: absolute;
  bottom: 0;
  width: 320px;
  height: 150px;
  z-index: 2;
}

.platform {
  position: absolute;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 280px;
  height: 25px;
  background: linear-gradient(to bottom, #666, #444, #333);
  border-radius: 12px;
  box-shadow: 
    0 6px 20px rgba(0, 0, 0, 0.6),
    inset 0 -2px 5px rgba(0, 0, 0, 0.5);
}

.platform::before {
  content: '';
  position: absolute;
  bottom: 25px;
  left: 50%;
  transform: translateX(-50%);
  width: 200px;
  height: 18px;
  background: linear-gradient(to bottom, #555, #333);
  border-radius: 8px;
  box-shadow: 0 3px 10px rgba(0, 0, 0, 0.4);
}

.platform-detail {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  width: 8px;
  height: 8px;
  background: radial-gradient(circle, #888, #555);
  border-radius: 50%;
  box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.5);
}

.platform-detail:nth-child(1) { left: 20%; }
.platform-detail:nth-child(2) { left: 50%; }
.platform-detail:nth-child(3) { left: 80%; }

.tower {
  position: absolute;
  bottom: 25px;
  width: 18px;
  height: 100px;
  background: linear-gradient(to right, #666, #555, #444);
  border-radius: 6px 6px 0 0;
  box-shadow: 
    0 4px 15px rgba(0, 0, 0, 0.5),
    inset -2px 0 4px rgba(0, 0, 0, 0.3);
}

.tower-left {
  left: 15px;
}

.tower-right {
  right: 15px;
}

.tower::after {
  content: '';
  position: absolute;
  top: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 28px;
  height: 12px;
  background: #d32f2f;
  border-radius: 50%;
  box-shadow: 0 0 10px rgba(211, 47, 47, 0.6);
}

.tower-light {
  position: absolute;
  top: 15px;
  left: 50%;
  transform: translateX(-50%);
  width: 6px;
  height: 6px;
  background: #4caf50;
  border-radius: 50%;
  box-shadow: 0 0 8px #4caf50;
  animation: towerLightBlink 2s ease-in-out infinite;
}

@keyframes towerLightBlink {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.3; }
}

/* Rocket - Clean Redesign */
.rocket {
  position: absolute;
  bottom: 120px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 5;
  transition: all 2.8s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.rocket.launching {
  bottom: 220%;
  transform: translateX(-50%) scale(0.6);
  opacity: 0;
}

/* Rocket Body Container */
.rocket-body {
  position: relative;
  width: 50px;
  filter: drop-shadow(0 8px 20px rgba(0, 0, 0, 0.4));
}

/* Cone at Top */
.rocket-cone {
  width: 0;
  height: 0;
  border-left: 25px solid transparent;
  border-right: 25px solid transparent;
  border-bottom: 40px solid #f44336;
  margin: 0 auto;
  position: relative;
}

/* Main Rocket Body */
.rocket-middle {
  width: 50px;
  height: 100px;
  background: linear-gradient(135deg, 
    #1976d2 0%, 
    #2196f3 50%, 
    #1976d2 100%
  );
  border-radius: 0 0 6px 6px;
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 12px 0;
  gap: 8px;
  box-shadow: 
    inset -2px 0 6px rgba(0, 0, 0, 0.3),
    inset 2px 0 6px rgba(255, 255, 255, 0.2);
}

/* Windows */
.rocket-window {
  width: 14px;
  height: 14px;
  background: radial-gradient(circle at 40% 40%, 
    #bbdefb 0%, 
    #64b5f6 50%, 
    #1565c0 100%
  );
  border: 2px solid #0d47a1;
  border-radius: 50%;
  box-shadow: 
    inset 1px 1px 2px rgba(255, 255, 255, 0.5),
    0 1px 3px rgba(0, 0, 0, 0.3);
}

/* Red Stripe */
.rocket-band {
  position: absolute;
  width: 100%;
  height: 5px;
  background: #d32f2f;
  top: 50%;
  transform: translateY(-50%);
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.3);
}

/* Rocket Fins */
.rocket-fin {
  position: absolute;
  bottom: -5px;
  width: 0;
  height: 0;
  border-bottom: 30px solid #f44336;
  border-top: 5px solid transparent;
}

.left-fin {
  left: -15px;
  border-left: 18px solid transparent;
  border-right: 3px solid #f44336;
}

.right-fin {
  right: -15px;
  border-right: 18px solid transparent;
  border-left: 3px solid #f44336;
}

/* Rocket Flames */
.rocket-flames {
  position: absolute;
  bottom: -40px;
  left: 50%;
  transform: translateX(-50%);
  width: 40px;
  height: 50px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.rocket-flames.active {
  animation: flameIntensify 0.5s ease-out forwards;
}

@keyframes flameIntensify {
  to {
    transform: translateX(-50%) scaleY(1.8) scaleX(1.3);
  }
}

.flame-layer {
  position: absolute;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  border-radius: 50% 50% 50% 50% / 60% 60% 40% 40%;
}

.flame-outer {
  width: 35px;
  height: 48px;
  background: linear-gradient(to bottom,
    #ffeb3b 0%,
    #ff9800 35%,
    #ff5722 70%,
    #d32f2f 100%
  );
  opacity: 0.9;
  filter: blur(2px);
  animation: flameFlicker 0.15s ease-in-out infinite alternate;
}

.flame-middle {
  width: 28px;
  height: 40px;
  background: linear-gradient(to bottom,
    #ffffff 0%,
    #fff9c4 25%,
    #ffeb3b 50%,
    #ff9800 100%
  );
  opacity: 0.85;
  filter: blur(1px);
  animation: flameFlicker 0.12s ease-in-out infinite alternate;
  animation-delay: 0.05s;
}

.flame-inner {
  width: 20px;
  height: 32px;
  background: linear-gradient(to bottom,
    #ffffff 0%,
    #fffde7 40%,
    #ffeb3b 100%
  );
  opacity: 0.8;
  animation: flameFlicker 0.1s ease-in-out infinite alternate;
  animation-delay: 0.1s;
}

@keyframes flameFlicker {
  0% {
    transform: translateX(-50%) scaleY(1);
  }
  100% {
    transform: translateX(-50%) scaleY(0.93);
  }
}

.rocket:not(.launching) .rocket-flames {
  animation: flameBounce 0.3s ease-in-out infinite;
}

@keyframes flameBounce {
  0%, 100% {
    transform: translateX(-50%) translateY(0);
  }
  50% {
    transform: translateX(-50%) translateY(-5px);
  }
}

/* Floating Animation */
.rocket:not(.launching) {
  animation: rocketFloat 4s ease-in-out infinite;
}

@keyframes rocketFloat {
  0%, 100% {
    transform: translateX(-50%) translateY(0);
  }
  50% {
    transform: translateX(-50%) translateY(-20px);
  }
}

/* Launch Smoke Effect - Enhanced */
.launch-smoke {
  position: absolute;
  bottom: 35px;
  width: 140px;
  height: 140px;
  background: radial-gradient(circle, 
    rgba(255, 255, 255, 0.9) 0%, 
    rgba(240, 240, 240, 0.75) 20%,
    rgba(200, 200, 200, 0.6) 40%,
    rgba(160, 160, 160, 0.4) 60%,
    rgba(120, 120, 120, 0.2) 80%,
    transparent 100%);
  border-radius: 50%;
  animation: expandSmoke 2.8s ease-out forwards;
  z-index: 1;
  filter: blur(8px);
}

.smoke-left {
  left: 50%;
  transform: translateX(-160%);
  animation-delay: 0.1s;
}

.smoke-center {
  left: 50%;
  transform: translateX(-50%);
  animation-delay: 0s;
  width: 160px;
  height: 160px;
}

.smoke-right {
  left: 50%;
  transform: translateX(60%);
  animation-delay: 0.15s;
}

@keyframes expandSmoke {
  0% {
    transform: translateX(var(--smoke-start-x, -50%)) scale(0.2);
    opacity: 1;
  }
  30% {
    opacity: 0.85;
  }
  60% {
    opacity: 0.6;
  }
  100% {
    transform: translateX(var(--smoke-start-x, -50%)) scale(5);
    opacity: 0;
  }
}

.smoke-left {
  --smoke-start-x: -160%;
}

.smoke-center {
  --smoke-start-x: -50%;
}

.smoke-right {
  --smoke-start-x: 60%;
}

/* Features Section */
.features {
  padding: 100px 10%;
  background: white;
}

.section-title {
  text-align: center;
  font-size: 3rem;
  font-weight: 800;
  color: #333;
  margin-bottom: 60px;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 40px;
  max-width: 1200px;
  margin: 0 auto;
}

.feature-card {
  text-align: center;
  padding: 40px 30px;
  border-radius: 20px;
  background: white;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.feature-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 15px 40px rgba(0, 0, 0, 0.15);
}

.feature-icon {
  font-size: 3.5rem;
  margin-bottom: 20px;
}

.feature-card h3 {
  font-size: 1.5rem;
  font-weight: 700;
  color: #667eea;
  margin-bottom: 15px;
}

.feature-card p {
  font-size: 1.1rem;
  color: #666;
  line-height: 1.6;
}

/* Animations */
@keyframes fadeInLeft {
  from {
    opacity: 0;
    transform: translateX(-50px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

@keyframes fadeInRight {
  from {
    opacity: 0;
    transform: translateX(50px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

/* Responsive Design */
@media (max-width: 1024px) {
  .hero {
    flex-direction: column;
    text-align: center;
    padding: 60px 5%;
  }

  .hero-content {
    max-width: 100%;
  }

  .title-main {
    font-size: 4rem;
  }

  .rocket-scene {
    height: 400px;
  }
}

@media (max-width: 768px) {
  .title-main {
    font-size: 3rem;
  }

  .title-tagline {
    font-size: 1.4rem;
  }

  .hero-description {
    font-size: 1.1rem;
  }

  .section-title {
    font-size: 2.2rem;
  }

  .features-grid {
    grid-template-columns: 1fr;
  }
}
</style>
