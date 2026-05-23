/* ═══════════════════════════════════════════════════════════
   Study Method Classifier — Vanilla JS
═══════════════════════════════════════════════════════════ */

const API = ''; // same server — Flask serves both the UI and the API

const METHOD_META = {
  'Active Recall': {
    icon: '🧠', color: '#6366f1',
    gradient: 'linear-gradient(135deg,#6366f1,#8b5cf6)',
    tagline: 'Test yourself. Remember everything.',
  },
  'Summarization': {
    icon: '✍️', color: '#10b981',
    gradient: 'linear-gradient(135deg,#10b981,#059669)',
    tagline: 'Read deeply. Write clearly. Understand fully.',
  },
  'Mind Mapping': {
    icon: '🗺️', color: '#f59e0b',
    gradient: 'linear-gradient(135deg,#f59e0b,#d97706)',
    tagline: 'Connect ideas. See the big picture.',
  },
};

const RATING_LABELS = {
  1:'Very Low', 2:'Low', 3:'Below Average', 4:'Slightly Below',
  5:'Average', 6:'Slightly Above', 7:'Above Average', 8:'High',
  9:'Very High', 10:'Excellent',
};

/* ── State ─────────────────────────────────────────────────── */
let currentStep = 0;
let answers = {};
let resultData = null;

/* ── Screen helpers ────────────────────────────────────────── */
function showScreen(id) {
  document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
  document.getElementById(id).classList.add('active');
  window.scrollTo(0, 0);
}

/* ══════════════════════════════════════════════════════════
   LANDING
══════════════════════════════════════════════════════════ */
function startQuiz() {
  currentStep = 0;
  answers = {};
  renderStep();
  showScreen('screen-quiz');
}

/* ══════════════════════════════════════════════════════════
   QUIZ
══════════════════════════════════════════════════════════ */
function renderStep() {
  const q = QUESTIONS[currentStep];
  const total = QUESTIONS.length;

  // Header
  document.getElementById('quiz-counter').textContent = `${currentStep + 1} / ${total}`;
  document.getElementById('progress-fill').style.width = `${(currentStep / total) * 100}%`;
  document.getElementById('step-label').textContent = `Question ${currentStep + 1}`;
  document.getElementById('quiz-question').textContent = q.question;
  document.getElementById('quiz-subtitle').textContent = q.subtitle;
  document.getElementById('quiz-error').classList.add('hidden');

  // Next button label
  const nextBtn = document.getElementById('next-btn');
  nextBtn.textContent = currentStep === total - 1 ? 'See My Results →' : 'Next →';
  nextBtn.disabled = true;

  // Render input
  const inputEl = document.getElementById('quiz-input');
  inputEl.innerHTML = '';

  if (q.type === 'choice') renderChoice(q, inputEl);
  else if (q.type === 'slider') renderSlider(q, inputEl);
  else if (q.type === 'rating') renderRating(q, inputEl);

  // Animate card
  const card = document.getElementById('quiz-card');
  card.style.animation = 'none';
  card.offsetHeight; // reflow
  card.style.animation = 'slideUp 0.3s ease';
}

/* ── Choice ── */
function renderChoice(q, container) {
  const grid = document.createElement('div');
  grid.className = 'choice-grid';

  q.options.forEach(opt => {
    const btn = document.createElement('button');
    btn.className = 'choice-option';
    btn.type = 'button';
    if (answers[q.key] === opt.value) btn.classList.add('selected');

    btn.innerHTML = `
      <span class="opt-icon">${opt.icon}</span>
      <span class="opt-label">${opt.label}</span>
      <span class="opt-desc">${opt.desc}</span>
    `;

    btn.addEventListener('click', () => {
      grid.querySelectorAll('.choice-option').forEach(b => b.classList.remove('selected'));
      btn.classList.add('selected');
      answers[q.key] = opt.value;
      document.getElementById('next-btn').disabled = false;
    });

    grid.appendChild(btn);
  });

  container.appendChild(grid);
  if (answers[q.key]) document.getElementById('next-btn').disabled = false;
}

/* ── Slider ── */
function renderSlider(q, container) {
  const current = answers[q.key] ?? q.defaultValue;
  answers[q.key] = current;

  const wrap = document.createElement('div');
  wrap.className = 'slider-wrap';
  wrap.innerHTML = `
    <div class="slider-display">
      <span class="slider-num" id="slider-val">${current}</span>
      <span class="slider-unit">${q.unit}</span>
    </div>
    <input type="range" min="${q.min}" max="${q.max}" step="${q.step}" value="${current}" id="slider-input" />
    <div class="slider-labels"><span>${q.min} ${q.unit}</span><span>${q.max} ${q.unit}</span></div>
  `;
  container.appendChild(wrap);

  const input = wrap.querySelector('#slider-input');
  updateSliderTrack(input);

  input.addEventListener('input', () => {
    const val = Number(input.value);
    answers[q.key] = val;
    wrap.querySelector('#slider-val').textContent = val;
    updateSliderTrack(input);
    document.getElementById('next-btn').disabled = false;
  });

  document.getElementById('next-btn').disabled = false;
}

function updateSliderTrack(input) {
  const pct = ((input.value - input.min) / (input.max - input.min)) * 100;
  input.style.background = `linear-gradient(to right, #6366f1 ${pct}%, rgba(255,255,255,0.1) ${pct}%)`;
}

/* ── Rating ── */
function renderRating(q, container) {
  const wrap = document.createElement('div');
  wrap.className = 'rating-wrap';

  const btns = document.createElement('div');
  btns.className = 'rating-buttons';

  const label = document.createElement('p');
  label.className = 'rating-label';
  label.innerHTML = answers[q.key]
    ? `<strong>${answers[q.key]}</strong> — ${RATING_LABELS[answers[q.key]]}`
    : '';

  for (let n = q.min; n <= q.max; n++) {
    const btn = document.createElement('button');
    btn.className = 'rating-btn';
    btn.type = 'button';
    btn.textContent = n;
    if (answers[q.key] === n) btn.classList.add('selected');

    btn.addEventListener('click', () => {
      btns.querySelectorAll('.rating-btn').forEach(b => b.classList.remove('selected'));
      btn.classList.add('selected');
      answers[q.key] = n;
      label.innerHTML = `<strong>${n}</strong> — ${RATING_LABELS[n]}`;
      document.getElementById('next-btn').disabled = false;
    });

    btns.appendChild(btn);
  }

  wrap.appendChild(btns);
  wrap.appendChild(label);
  container.appendChild(wrap);

  if (answers[q.key]) document.getElementById('next-btn').disabled = false;
}

/* ── Navigation ── */
function quizBack() {
  if (currentStep === 0) { showScreen('screen-landing'); return; }
  currentStep--;
  renderStep();
}

async function nextStep() {
  const q = QUESTIONS[currentStep];

  // Ensure slider default is saved
  if (q.type === 'slider' && answers[q.key] === undefined) {
    answers[q.key] = q.defaultValue;
  }

  if (currentStep < QUESTIONS.length - 1) {
    currentStep++;
    renderStep();
    return;
  }

  // Last step — submit
  const btn = document.getElementById('next-btn');
  btn.disabled = true;
  btn.textContent = 'Analysing…';
  document.getElementById('quiz-error').classList.add('hidden');

  try {
    const res = await fetch(`${API}/api/classify`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ answers }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || 'Classification failed');
    resultData = data;
    renderResult(data);
    showScreen('screen-result');
  } catch (err) {
    const errEl = document.getElementById('quiz-error');
    errEl.textContent = '⚠️ ' + err.message;
    errEl.classList.remove('hidden');
    btn.disabled = false;
    btn.textContent = 'See My Results →';
  }
}

/* ══════════════════════════════════════════════════════════
   RESULT
══════════════════════════════════════════════════════════ */
function renderResult(data) {
  const meta = METHOD_META[data.method] || {};

  // Hero
  document.getElementById('result-hero').style.background = meta.gradient;
  document.getElementById('result-icon').textContent = meta.icon;
  document.getElementById('result-name').textContent = data.method;
  document.getElementById('result-tagline').textContent = meta.tagline;
  document.getElementById('result-confidence').textContent = `${data.confidence}% match`;

  // Score bars
  const barsEl = document.getElementById('score-bars');
  barsEl.innerHTML = '';
  data.scores.forEach(s => {
    const m = METHOD_META[s.method] || {};
    const isTop = s.method === data.method;
    const bar = document.createElement('div');
    bar.className = 'score-bar';
    bar.innerHTML = `
      <div class="score-bar__header">
        <span class="score-bar__icon">${m.icon || ''}</span>
        <span class="score-bar__name ${isTop ? 'top' : ''}">${s.method}</span>
        <span class="score-bar__pct">${s.probability}%</span>
      </div>
      <div class="score-bar__track">
        <div class="score-bar__fill" style="width:0%;background:${m.gradient || m.color}"></div>
      </div>
    `;
    barsEl.appendChild(bar);
    // Animate bar after paint
    setTimeout(() => {
      bar.querySelector('.score-bar__fill').style.width = `${s.probability}%`;
    }, 100);
  });

  // Tabs
  const tabsEl = document.getElementById('tabs');
  tabsEl.innerHTML = '';
  const alt = data.scores.find(s => s.method !== data.method);

  const mainTab = makeTab(`${meta.icon} ${data.method}`, true, () => loadTips(data.method, mainTab));
  tabsEl.appendChild(mainTab);

  if (alt) {
    const altMeta = METHOD_META[alt.method] || {};
    const altTab = makeTab(`Also try: ${alt.method}`, false, () => loadTips(alt.method, altTab));
    tabsEl.appendChild(altTab);
  }

  // Load main tips immediately
  loadTips(data.method, mainTab);
}

function makeTab(label, active, onClick) {
  const btn = document.createElement('button');
  btn.className = `tab-btn ${active ? 'active' : ''}`;
  btn.textContent = label;
  btn.addEventListener('click', () => {
    document.querySelectorAll('.tab-btn').forEach(t => t.classList.remove('active'));
    btn.classList.add('active');
    onClick();
  });
  return btn;
}

async function loadTips(method, tabBtn) {
  const content = document.getElementById('tips-content');
  content.innerHTML = '<p class="tips-loading">Loading tips…</p>';

  try {
    const res = await fetch(`${API}/api/tips/${encodeURIComponent(method)}`);
    const tips = await res.json();
    renderTips(tips, method);
  } catch {
    content.innerHTML = '<p class="tips-loading">Could not load tips.</p>';
  }
}

function renderTips(tips, method) {
  const meta = METHOD_META[method] || {};
  const content = document.getElementById('tips-content');

  const tipItems = tips.tips.map((tip, i) => `
    <li>
      <span class="tips-num" style="color:${meta.color}">${i + 1}</span>
      <span>${tip}</span>
    </li>
  `).join('');

  content.innerHTML = `
    <p class="tips-desc">${tips.description}</p>
    <div class="tips-best-for">
      <span class="tips-best-label">Best for</span>
      <span class="tips-best-value">${tips.best_for}</span>
    </div>
    <p class="tips-heading">How to get started</p>
    <ol class="tips-list">${tipItems}</ol>
    <div class="tips-avoid">
      <span class="tips-avoid-label">⚠️ Watch out</span>
      <span>${tips.avoid}</span>
    </div>
  `;
}

/* ══════════════════════════════════════════════════════════
   RESTART
══════════════════════════════════════════════════════════ */
function restart() {
  currentStep = 0;
  answers = {};
  resultData = null;
  showScreen('screen-landing');
}
