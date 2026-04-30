// ===== STATE =====
let selected = { category: '', budget: '' };

const CATEGORY_ICONS = {
  beach: '🏖️', nightlife: '🎉', nature: '🌿',
  historical: '🏰', temple: '🛕', viewpoint: '🌅'
};
const CATEGORY_FACTS = {
  beach: 'Sun, sand & surf await',
  nightlife: 'Dance till dawn in paradise',
  nature: 'Lush trails & waterfalls',
  historical: 'Centuries of rich heritage',
  temple: 'Spiritual & serene spots',
  viewpoint: 'Breathtaking panoramas'
};

// ===== PARTICLES =====
function initParticles() {
  const container = document.getElementById('particles');
  const colors = ['#0cc9b0', '#ffd166', '#ff6b6b', '#06b6d4'];
  for (let i = 0; i < 25; i++) {
    const p = document.createElement('div');
    p.classList.add('particle');
    const size = Math.random() * 8 + 3;
    p.style.cssText = `
      width:${size}px; height:${size}px;
      left:${Math.random() * 100}%;
      background:${colors[Math.floor(Math.random() * colors.length)]};
      animation-duration:${Math.random() * 15 + 10}s;
      animation-delay:${Math.random() * 10}s;
    `;
    container.appendChild(p);
  }
}

// ===== CHIP SELECTION =====
function selectChip(el, type) {
  const grid = document.getElementById(type + '-grid');
  grid.querySelectorAll('.chip').forEach(c => c.classList.remove('active'));
  el.classList.add('active');
  selected[type] = el.dataset.value;
}

// ===== GET RECOMMENDATIONS =====
async function getRecommendations() {
  const { category, budget } = selected;
  const preference = document.getElementById('pref-input').value.trim();

  if (!category) return showError('Please select an experience category.');
  if (!budget)   return showError('Please select a budget range.');

  hideError();
  setLoading(true);

  try {
    const res = await fetch('/recommend', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ category, budget, preference })
    });

    if (!res.ok) throw new Error(`Server error: ${res.status}`);
    const data = await res.json();
    renderResults(data.recommended_places, category, budget);
  } catch (err) {
    showError('Could not reach the API. Make sure the FastAPI server is running.');
    console.error(err);
  } finally {
    setLoading(false);
  }
}

// ===== RENDER RESULTS =====
function renderResults(places, category, budget) {
  const section  = document.getElementById('results-section');
  const grid     = document.getElementById('results-grid');
  const badge    = document.getElementById('results-badge');
  const title    = document.getElementById('results-title');

  title.textContent = `🎯 Top ${places.length} Picks for You`;
  badge.textContent = `${category.charAt(0).toUpperCase() + category.slice(1)} · ${budget.charAt(0).toUpperCase() + budget.slice(1)} Budget`;

  grid.innerHTML = '';

  const icon = CATEGORY_ICONS[category] || '📍';
  const fact = CATEGORY_FACTS[category] || '';

  places.forEach((place, idx) => {
    const card = document.createElement('div');
    card.classList.add('place-card');
    card.style.animationDelay = `${idx * 0.1}s`;

    const stars = getStars();
    card.innerHTML = `
      <div class="card-rank">
        <div class="rank-badge">#${idx + 1}</div>
        <div class="rank-stars">${stars}</div>
      </div>
      <div class="card-body">
        <div class="card-icon">${icon}</div>
        <div class="card-name">${place}</div>
        <div class="card-meta">${fact}</div>
        <span class="card-tag">${category}</span>
      </div>
    `;
    grid.appendChild(card);
  });

  section.classList.remove('hidden');
  section.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function getStars() {
  const ratings = ['4.2', '4.3', '4.4', '4.5', '4.6', '4.7', '4.8'];
  const r = parseFloat(ratings[Math.floor(Math.random() * ratings.length)]);
  return '★'.repeat(Math.floor(r)) + `<span style="opacity:.4">★</span>`.repeat(5 - Math.floor(r)) + ` ${r}`;
}

// ===== RESET =====
function resetForm() {
  selected = { category: '', budget: '' };
  document.querySelectorAll('.chip').forEach(c => c.classList.remove('active'));
  document.getElementById('pref-input').value = '';
  document.getElementById('results-section').classList.add('hidden');
  document.getElementById('results-grid').innerHTML = '';
  hideError();
  document.getElementById('finder').scrollIntoView({ behavior: 'smooth' });
}

// ===== HELPERS =====
function setLoading(on) {
  const btn    = document.getElementById('submit-btn');
  const text   = document.getElementById('btn-text');
  const loader = document.getElementById('btn-loader');
  btn.disabled = on;
  text.classList.toggle('hidden', on);
  loader.classList.toggle('hidden', !on);
}
function showError(msg) {
  const box = document.getElementById('error-box');
  document.getElementById('error-msg').textContent = msg;
  box.classList.remove('hidden');
  box.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}
function hideError() {
  document.getElementById('error-box').classList.add('hidden');
}

// ===== SCROLL FADE-IN =====
function initScrollAnimations() {
  const observer = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        e.target.style.opacity = '1';
        e.target.style.transform = 'translateY(0)';
      }
    });
  }, { threshold: 0.15 });

  document.querySelectorAll('.step, .tech-card, .stat').forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(24px)';
    el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(el);
  });
}

// ===== INIT =====
document.addEventListener('DOMContentLoaded', () => {
  initParticles();
  initScrollAnimations();
});
