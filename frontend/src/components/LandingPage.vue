<template>
  <div class="landing-page" :class="{ launching: isLaunching }">
    <!-- Particle Background -->
    <div class="particles-container">
      <div v-for="i in 50" :key="i" class="particle" :style="getParticleStyle(i)"></div>
    </div>
    
    <!-- Cloud Overlay -->
    <div class="cloud-overlay" :class="{ active: isLaunching }">
      <div class="cloud cloud-1"></div>
      <div class="cloud cloud-2"></div>
      <div class="cloud cloud-3"></div>
      <div class="cloud cloud-4"></div>
      <div class="cloud cloud-5"></div>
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
          
          <!-- Smoke -->
          <div class="rocket-smoke">
            <div class="smoke-puff smoke-1"></div>
            <div class="smoke-puff smoke-2"></div>
            <div class="smoke-puff smoke-3"></div>
            <div class="smoke-puff smoke-4"></div>
            <div class="smoke-puff smoke-5"></div>
            <div class="smoke-puff smoke-6"></div>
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
  
  // Navigate after the rocket launches
  setTimeout(() => {
    router.push('/builder')
  }, 2800)
}

// Enhanced entrance animations
onMounted(() => {
  // Fade in hero content
  if (heroContent.value) {
    setTimeout(() => {
      heroContent.value.style.opacity = '1'
      heroContent.value.style.transform = 'translateX(0)'
    }, 300)
  }
})
</script>

<style scoped>
/* Base Styles */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

.landing-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  overflow-x: hidden;
  position: relative;
  transform-style: preserve-3d;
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

/* Cloud Overlay */
.cloud-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 50;
  opacity: 0;
  transition: opacity 1.5s ease-in;
}

.cloud-overlay.active {
  opacity: 1;
}

.cloud {
  position: absolute;
  background: radial-gradient(ellipse at center, rgba(255, 255, 255, 0.9), rgba(240, 240, 240, 0.7), rgba(255, 255, 255, 0.5));
  border-radius: 50%;
  filter: blur(40px);
  animation: cloudFloat 8s ease-in-out infinite;
}

.cloud-1 {
  width: 300px;
  height: 150px;
  top: 20%;
  left: -150px;
  animation: cloudDriftIn 2s ease-out forwards, cloudFloat 8s ease-in-out infinite 2s;
}

.cloud-2 {
  width: 400px;
  height: 200px;
  top: 50%;
  left: -200px;
  animation: cloudDriftIn 2.2s ease-out 0.3s forwards, cloudFloat 8s ease-in-out infinite 2.2s;
}

.cloud-3 {
  width: 350px;
  height: 180px;
  top: 70%;
  left: -180px;
  animation: cloudDriftIn 2.5s ease-out 0.6s forwards, cloudFloat 8s ease-in-out infinite 2.5s;
}

.cloud-4 {
  width: 320px;
  height: 160px;
  top: 30%;
  right: -160px;
  animation: cloudDriftInRight 2.1s ease-out 0.2s forwards, cloudFloat 8s ease-in-out infinite 2.1s;
}

.cloud-5 {
  width: 380px;
  height: 190px;
  top: 60%;
  right: -190px;
  animation: cloudDriftInRight 2.4s ease-out 0.5s forwards, cloudFloat 8s ease-in-out infinite 2.4s;
}

@keyframes cloudDriftIn {
  0% {
    transform: translateX(0);
  }
  100% {
    transform: translateX(calc(50vw + 150px));
  }
}

@keyframes cloudDriftInRight {
  0% {
    transform: translateX(0);
  }
  100% {
    transform: translateX(calc(-50vw - 150px));
  }
}

@keyframes cloudFloat {
  0%, 100% {
    transform: translateY(0);
  }
  50% {
    transform: translateY(-30px);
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
}

.hero-content {
  flex: 1;
  max-width: 600px;
  z-index: 10;
  opacity: 0;
  transform: translateX(-50px);
  transition: all 1s cubic-bezier(0.34, 1.56, 0.64, .5);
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
  font-weight: 300;
  color: rgba(255, 255, 255, 0.95);
  letter-spacing: 1px;
}

.hero-description {
  font-size: 1.3rem;
  color: rgba(255, 255, 255, 0.9);
  line-height: 1.6;
  margin-bottom: 40px;
}

.cta-button {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  padding: 18px 40px;
  font-size: 1.2rem;
  font-weight: 600;
  color: #764ba2;
  background: white;
  border: none;
  border-radius: 50px;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.2);
  position: relative;
  animation: ctaPulse 2s ease-in-out infinite;
}

@keyframes ctaPulse {
  0%, 100% {
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.2), 0 0 0 0 rgba(255, 255, 255, 0.7);
  }
  50% {
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.2), 0 0 0 15px rgba(255, 255, 255, 0);
  }
}

.cta-button:hover:not(:disabled) {
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 12px 40px rgba(0, 0, 0, 0.3);
  animation: none;
}

.cta-button:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}

.arrow-icon {
  width: 24px;
  height: 24px;
  transition: transform 0.3s ease;
}

.cta-button:hover:not(:disabled) .arrow-icon {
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
  transform-origin: center center;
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

.tower-left { left: 10px; }
.tower-right { right: 10px; }

.tower-light {
  position: absolute;
  top: 10px;
  left: 50%;
  transform: translateX(-50%);
  width: 8px;
  height: 8px;
  background: #ff3333;
  border-radius: 50%;
  box-shadow: 0 0 10px #ff3333, 0 0 20px #ff3333;
  animation: blinkLight 1.5s ease-in-out infinite;
}

@keyframes blinkLight {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.3; }
}

/* Rocket */
.rocket {
  position: absolute;
  bottom: 130px;
  left: 50%;
  transform: translateX(-50%);
  animation: rocketFloat 4s ease-in-out infinite;
  z-index: 5;
}

.rocket.launching {
  animation: rocketLaunch 2.8s cubic-bezier(0.4, 0, 0.6, 1) forwards;
}

@keyframes rocketLaunch {
  0% {
    transform: translateX(-50%) translateY(0) scale(1);
    filter: drop-shadow(0 0 0px rgba(255, 150, 0, 0));
  }
  100% {
    transform: translateX(-50%) translateY(-550px) scale(0.6);
    filter: drop-shadow(0 0 40px rgba(255, 150, 0, 0.9));
  }
}

@keyframes rocketFloat {
  0%, 100% { transform: translateX(-50%) translateY(0); }
  50% { transform: translateX(-50%) translateY(-20px); }
}

.rocket-body {
  position: relative;
  width: 50px;
  display: flex;
  flex-direction: column;
  align-items: center;
}

/* Rocket Cone */
.rocket-cone {
  width: 0;
  height: 0;
  border-left: 25px solid transparent;
  border-right: 25px solid transparent;
  border-bottom: 40px solid #dc3545;
  filter: drop-shadow(0 -2px 4px rgba(0, 0, 0, 0.3));
}

/* Main Body */
.rocket-middle {
  width: 50px;
  height: 100px;
  background: linear-gradient(to bottom, #4169e1, #1e40af);
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-around;
  padding: 10px 0;
  box-shadow: 
    inset 2px 0 4px rgba(255, 255, 255, 0.3),
    inset -2px 0 4px rgba(0, 0, 0, 0.3);
}

/* Windows */
.rocket-window {
  width: 12px;
  height: 12px;
  background: radial-gradient(circle, #87ceeb, #4682b4);
  border-radius: 50%;
  border: 2px solid #1e40af;
  box-shadow: 
    inset 0 -2px 4px rgba(0, 0, 0, 0.3),
    0 2px 4px rgba(0, 0, 0, 0.2);
}

/* Red Stripe */
.rocket-band {
  position: absolute;
  bottom: 15px;
  width: 100%;
  height: 8px;
  background: #dc3545;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
}

/* Fins */
.rocket-fin {
  position: absolute;
  bottom: 0;
  width: 30px;
  height: 45px;
  background: linear-gradient(135deg, #dc3545, #b02a37);
  clip-path: polygon(50% 0%, 100% 100%, 0% 100%);
  filter: drop-shadow(0 2px 4px rgba(0, 0, 0, 0.3));
}

.left-fin {
  left: -20px;
  transform: rotate(-15deg);
}

.right-fin {
  right: -20px;
  transform: rotate(15deg);
}

/* Flames */
.rocket-flames {
  position: absolute;
  bottom: -40px;
  left: 50%;
  transform: translateX(-50%);
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0.8;
}

.rocket-flames.active {
  opacity: 1;
}

.flame-layer {
  position: absolute;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  border-radius: 50% 50% 50% 50% / 60% 60% 40% 40%;
}

.flame-outer {
  width: 40px;
  height: 50px;
  background: radial-gradient(ellipse at center, rgba(255, 200, 0, 0.9), rgba(255, 100, 0, 0.6));
  filter: blur(3px);
  animation: flameFlicker 0.15s ease-in-out infinite;
}

.flame-middle {
  width: 30px;
  height: 40px;
  background: radial-gradient(ellipse at center, rgba(255, 150, 0, 0.95), rgba(255, 80, 0, 0.7));
  filter: blur(2px);
  animation: flameFlicker 0.12s ease-in-out infinite 0.05s;
}

.flame-inner {
  width: 20px;
  height: 30px;
  background: radial-gradient(ellipse at center, rgba(255, 255, 100, 1), rgba(255, 200, 0, 0.9));
  filter: blur(1px);
  animation: flameFlicker 0.1s ease-in-out infinite 0.1s;
}

@keyframes flameFlicker {
  0%, 100% { transform: translateX(-50%) scaleY(1); }
  50% { transform: translateX(-50%) scaleY(0.93); }
}

.rocket-flames.active .flame-layer {
  animation: flameFlicker 0.1s ease-in-out infinite, flameBounce 0.3s ease-in-out infinite, flameIntensify 0.5s ease-out forwards;
}

@keyframes flameBounce {
  0%, 100% { transform: translateX(-50%) scaleY(1); }
  50% { transform: translateX(-50%) scaleY(1.15); }
}

@keyframes flameIntensify {
  0% { 
    transform: translateX(-50%) scaleY(1);
    filter: blur(2px);
  }
  100% { 
    transform: translateX(-50%) scaleY(2.5) scaleX(1.8);
    filter: blur(6px);
  }
}

/* Smoke */
.rocket-smoke {
  position: absolute;
  bottom: -80px;
  left: 50%;
  transform: translateX(-50%);
  width: 60px;
  height: 60px;
  pointer-events: none;
}

.smoke-puff {
  position: absolute;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 25px;
  height: 25px;
  background: radial-gradient(circle, rgba(200, 200, 200, 0.7), rgba(150, 150, 150, 0.4), transparent);
  border-radius: 50%;
  opacity: 0.8;
  filter: blur(5px);
}

.smoke-1 {
  animation: smokeRise 2s ease-out infinite;
}

.smoke-2 {
  animation: smokeRise 2s ease-out infinite 0.4s;
  left: 40%;
}

.smoke-3 {
  animation: smokeRise 2s ease-out infinite 0.8s;
  left: 60%;
}

.smoke-4 {
  animation: smokeRise 2s ease-out infinite 1.2s;
  left: 35%;
}

.smoke-5 {
  animation: smokeRise 2s ease-out infinite 1.6s;
  left: 65%;
}

.smoke-6 {
  animation: smokeRise 2s ease-out infinite 0.2s;
  left: 50%;
}

@keyframes smokeRise {
  0% {
    transform: translateX(-50%) translateY(0) scale(1);
    opacity: 0.7;
  }
  50% {
    transform: translateX(-50%) translateY(-30px) scale(1.5);
    opacity: 0.4;
  }
  100% {
    transform: translateX(-50%) translateY(-60px) scale(2);
    opacity: 0;
  }
}

.rocket.launching .smoke-puff {
  animation: smokeRiseFast 0.6s ease-out infinite;
}

.rocket.launching .smoke-2 {
  animation-delay: 0.15s;
}

.rocket.launching .smoke-3 {
  animation-delay: 0.3s;
}

.rocket.launching .smoke-4 {
  animation-delay: 0.45s;
}

.rocket.launching .smoke-5 {
  animation-delay: 0.2s;
}

.rocket.launching .smoke-6 {
  animation-delay: 0.1s;
}

@keyframes smokeRiseFast {
  0% {
    transform: translateX(-50%) translateY(0) scale(1);
    opacity: 0.9;
  }
  50% {
    transform: translateX(-50%) translateY(-50px) scale(2.5);
    opacity: 0.6;
  }
  100% {
    transform: translateX(-50%) translateY(-100px) scale(4);
    opacity: 0;
  }
}

/* Features Section */
.features {
  padding: 100px 10%;
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  position: relative;
  z-index: 2;
}

.section-title {
  font-size: 3rem;
  font-weight: 800;
  color: white;
  text-align: center;
  margin-bottom: 60px;
  text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 40px;
  max-width: 1200px;
  margin: 0 auto;
}

.feature-card {
  background: rgba(255, 255, 255, 0.95);
  padding: 40px 30px;
  border-radius: 20px;
  text-align: center;
  transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
}

.feature-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.2);
}

.feature-icon {
  font-size: 3rem;
  margin-bottom: 20px;
}

.feature-card h3 {
  font-size: 1.5rem;
  font-weight: 700;
  color: #764ba2;
  margin-bottom: 15px;
}

.feature-card p {
  font-size: 1rem;
  color: #666;
  line-height: 1.6;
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
    height: 500px;
  }
}

@media (max-width: 768px) {
  .title-main {
    font-size: 3rem;
  }

  .title-tagline {
    font-size: 1.3rem;
  }

  .hero-description {
    font-size: 1.1rem;
  }

  .features-grid {
    grid-template-columns: 1fr;
    gap: 30px;
  }

  .rocket-scene {
    height: 400px;
  }
}
</style>
