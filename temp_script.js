
  const navToggle = document.querySelector('.nav-toggle');
  const navLinks = document.querySelector('.nav-links');

  if (navToggle && navLinks) {
    navToggle.addEventListener('click', () => {
      const isOpen = navLinks.classList.toggle('is-open');
      navToggle.setAttribute('aria-expanded', String(isOpen));
    });
  }

  document.querySelectorAll('a[href^="#"]').forEach(a => {
    a.addEventListener('click', function(e) {
      const href = this.getAttribute('href');
      if (!href || href === '#') {
        return;
      }
      const t = document.querySelector(href);
      if (t) {
        e.preventDefault();
        t.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
      if (navLinks && navLinks.classList.contains('is-open') && window.innerWidth <= 900) {
        navLinks.classList.remove('is-open');
        if (navToggle) navToggle.setAttribute('aria-expanded', 'false');
      }
    });
  });

  const magneticButtons = document.querySelectorAll('.btn-magnetic');
  magneticButtons.forEach(button => {
    const container = button.closest('.hero-actions');
    if (!container) return;
    container.addEventListener('pointermove', e => {
      const rect = container.getBoundingClientRect();
      const x = (e.clientX - rect.left) / rect.width - 0.5;
      const y = (e.clientY - rect.top) / rect.height - 0.5;
      button.style.transform = `translate(${x * 12}px, ${y * 10}px)`;
    });
    container.addEventListener('pointerleave', () => {
      button.style.transform = 'translate(0, 0)';
    });
  });

  const heroCanvas = document.querySelector('.hero-canvas');
  if (heroCanvas && heroCanvas.getContext) {
    const ctx = heroCanvas.getContext('2d');
    const points = [];
    const pointCount = 24;
    const pointer = { x: null, y: null };
    let width = 0;
    let height = 0;

    function resizeCanvas() {
      width = heroCanvas.clientWidth;
      height = heroCanvas.clientHeight;
      const scale = window.devicePixelRatio || 1;
      heroCanvas.width = width * scale;
      heroCanvas.height = height * scale;
      ctx.setTransform(scale, 0, 0, scale, 0, 0);
      if (!points.length) {
        for (let i = 0; i < pointCount; i += 1) {
          points.push({
            x: Math.random() * width,
            y: Math.random() * height,
            vx: (Math.random() - 0.5) * 0.18,
            vy: (Math.random() - 0.5) * 0.18,
            radius: Math.random() * 1.4 + 0.9,
          });
        }
      }
    }

    function drawCanvas() {
      if (!ctx) return;
      ctx.clearRect(0, 0, width, height);
      ctx.fillStyle = 'rgba(255,255,255,0.08)';
      points.forEach(point => {
        point.x += point.vx;
        point.y += point.vy;
        if (point.x < 0 || point.x > width) point.vx *= -1;
        if (point.y < 0 || point.y > height) point.vy *= -1;
        const dx = pointer.x === null ? 0 : (pointer.x - point.x) * 0.04;
        const dy = pointer.y === null ? 0 : (pointer.y - point.y) * 0.04;
        ctx.beginPath();
        ctx.arc(point.x + dx, point.y + dy, point.radius, 0, Math.PI * 2);
        ctx.fill();
      });
      ctx.strokeStyle = 'rgba(0,194,232,0.18)';
      ctx.lineWidth = 0.9;
      for (let i = 0; i < points.length; i += 1) {
        for (let j = i + 1; j < points.length; j += 1) {
          const a = points[i];
          const b = points[j];
          const dx = a.x - b.x;
          const dy = a.y - b.y;
          const dist = Math.sqrt(dx * dx + dy * dy);
          if (dist < 140) {
            ctx.globalAlpha = 1 - dist / 140;
            ctx.beginPath();
            ctx.moveTo(a.x, a.y);
            ctx.lineTo(b.x, b.y);
            ctx.stroke();
          }
        }
      }
      ctx.globalAlpha = 1;
      requestAnimationFrame(drawCanvas);
    }

    const heroSection = document.querySelector('.hero');
    if (heroSection) {
      heroSection.addEventListener('pointermove', e => {
        const rect = heroSection.getBoundingClientRect();
        pointer.x = e.clientX - rect.left;
        pointer.y = e.clientY - rect.top;
      });
      heroSection.addEventListener('pointerleave', () => {
        pointer.x = null;
        pointer.y = null;
      });
    }

    window.addEventListener('resize', resizeCanvas);
    resizeCanvas();
    requestAnimationFrame(drawCanvas);
  }

  console.log('%cKorva Labs%c command palette loaded.', 'color:#00d3ff;font-size:1.25rem;font-weight:700;', 'color:#cfd9e8;font-size:1rem;');

