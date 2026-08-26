/* Shared behaviour for every page.
   Each block guards on the elements it needs, so role pages that have no
   hero canvas simply skip that section. */

// ---------- nav border on scroll ----------
const nav = document.getElementById('nav');
if (nav) {
  addEventListener('scroll', () => nav.classList.toggle('scrolled', scrollY > 30), { passive: true });
}

// ---------- reveal on scroll ----------
const revealables = document.querySelectorAll('.reveal');
if (revealables.length) {
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    });
  }, { threshold: .12 });
  revealables.forEach(el => io.observe(el));
}

// ---------- hero node graph (home page only) ----------
const canvas = document.getElementById('graph');
if (canvas) {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const ctx = canvas.getContext('2d');
  let W, H, nodes = [], raf, playing = false, heroOnScreen = true;
  const COUNT = window.innerWidth < 700 ? 26 : 46;
  const LINK = 150;

  function size() {
    const dpr = Math.min(devicePixelRatio || 1, 2);
    W = canvas.clientWidth; H = canvas.clientHeight;
    canvas.width = W * dpr; canvas.height = H * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  function init() {
    nodes = [];
    for (let i = 0; i < COUNT; i++) {
      nodes.push({
        x: Math.random() * W, y: Math.random() * H,
        vx: (Math.random() - .5) * .28, vy: (Math.random() - .5) * .28,
        r: Math.random() * 1.8 + 1.1,
        gold: Math.random() < .16
      });
    }
  }
  function edges(alpha) {
    for (let i = 0; i < nodes.length; i++) {
      for (let j = i + 1; j < nodes.length; j++) {
        const a = nodes[i], b = nodes[j];
        const d = Math.hypot(a.x - b.x, a.y - b.y);
        if (d < LINK) {
          ctx.strokeStyle = 'rgba(127,168,140,' + (1 - d / LINK) * alpha + ')';
          ctx.lineWidth = .7;
          ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
        }
      }
    }
  }
  function draw() {
    ctx.clearRect(0, 0, W, H);
    edges(.30);
    for (const n of nodes) {
      ctx.beginPath(); ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
      ctx.fillStyle = n.gold ? 'rgba(201,168,106,.95)' : 'rgba(127,168,140,.7)';
      ctx.fill();
      if (n.gold) {
        ctx.beginPath(); ctx.arc(n.x, n.y, n.r + 3.5, 0, Math.PI * 2);
        ctx.strokeStyle = 'rgba(201,168,106,.25)'; ctx.lineWidth = 1; ctx.stroke();
      }
      n.x += n.vx; n.y += n.vy;
      if (n.x < 0 || n.x > W) n.vx *= -1;
      if (n.y < 0 || n.y > H) n.vy *= -1;
    }
    if (playing) raf = requestAnimationFrame(draw);
  }
  function drawStatic() {
    for (const n of nodes) { n.vx = 0; n.vy = 0; }
    ctx.clearRect(0, 0, W, H);
    edges(.25);
    for (const n of nodes) {
      ctx.beginPath(); ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
      ctx.fillStyle = n.gold ? 'rgba(201,168,106,.9)' : 'rgba(127,168,140,.6)';
      ctx.fill();
    }
  }
  function play() {
    if (reduce || playing || !heroOnScreen) return;
    playing = true; raf = requestAnimationFrame(draw);
  }
  function pause() { playing = false; cancelAnimationFrame(raf); }
  function start() {
    pause(); size(); init();
    if (reduce) drawStatic(); else play();
  }

  addEventListener('resize', () => {
    clearTimeout(window._rz);
    window._rz = setTimeout(start, 200);
  });

  // stop burning frames once the hero has scrolled away
  const hero = document.querySelector('.hero');
  if (hero) {
    new IntersectionObserver(es => {
      heroOnScreen = es[0].isIntersecting;
      heroOnScreen ? play() : pause();
    }).observe(hero);
  }

  start();
}
