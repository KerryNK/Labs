(() => {
  const navToggle = document.querySelector('.nav-toggle');
  const navLinks = document.querySelector('.nav-links');

  if (navToggle && navLinks) {
    navToggle.addEventListener('click', () => {
      const isOpen = navLinks.classList.toggle('is-open');
      navToggle.setAttribute('aria-expanded', String(isOpen));
    });
  }

  document.querySelectorAll('a[href^="#"]').forEach((link) => {
    link.addEventListener('click', (event) => {
      const href = link.getAttribute('href');
      if (!href || href === '#') return;

      const target = document.querySelector(href);
      if (!target) return;

      event.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });

      if (navLinks?.classList.contains('is-open') && window.innerWidth <= 900) {
        navLinks.classList.remove('is-open');
        navToggle?.setAttribute('aria-expanded', 'false');
      }
    });
  });

  document.querySelectorAll('.btn-magnetic').forEach((button) => {
    const container = button.closest('.hero-actions');
    if (!container) return;

    container.addEventListener('pointermove', (event) => {
      const rect = container.getBoundingClientRect();
      const x = (event.clientX - rect.left) / rect.width - 0.5;
      const y = (event.clientY - rect.top) / rect.height - 0.5;
      button.style.transform = `translate(${x * 12}px, ${y * 10}px)`;
    });

    container.addEventListener('pointerleave', () => {
      button.style.transform = 'translate(0, 0)';
    });
  });

  const customCursor = document.querySelector('.custom-cursor');
  const hoverTargets = document.querySelectorAll(
    'a, button, .team-card, .venture-row, .contact-link, .btn-primary, .btn-ghost, .nav-toggle'
  );

  if (customCursor) {
    document.addEventListener('pointermove', (event) => {
      customCursor.style.left = `${event.clientX}px`;
      customCursor.style.top = `${event.clientY}px`;
    });

    hoverTargets.forEach((target) => {
      target.addEventListener('pointerenter', () => customCursor.classList.add('cursor-hover'));
      target.addEventListener('pointerleave', () => customCursor.classList.remove('cursor-hover'));
    });
  }

  const revealElements = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const revealObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      });
    }, { threshold: 0.2 });

    revealElements.forEach((element) => revealObserver.observe(element));
  } else {
    revealElements.forEach((element) => element.classList.add('is-visible'));
  }

  const escapeHtml = (value) => String(value).replace(/[&<>'"]/g, (character) => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    "'": '&#39;',
    '"': '&quot;',
  })[character]);

  const articlesGrid = document.querySelector('#articles-grid');
  const researchArticlesGrid = document.querySelector('#research-articles-grid');

  if (!articlesGrid && !researchArticlesGrid) return;

  fetch('/api/documents/', { headers: { Accept: 'application/json' } })
    .then((response) => {
      if (!response.ok) throw new Error('Articles unavailable');
      return response.json();
    })
    .then(({ documents }) => {
      const renderCards = (publishedArticles) => publishedArticles.map((document) => {
        const articleUrl = document.title === 'Do You Really Need a Website for Your Business in Kenya?'
          ? '/blog/do-you-need-a-website-kenya/'
          : document.title === 'The Vibe-Coding Pre-Flight Checklist'
            ? '/research/vibe-coding-security-checklist'
            : document.file;

        const label = document.category === 'Research' ? 'Read research brief' : 'Read article';
        const date = new Date(document.created_at).toLocaleDateString('en-GB', {
          day: '2-digit',
          month: 'short',
          year: 'numeric',
        });

        return `
          <article class="article-card reveal is-visible">
            <div class="article-meta">
              <span>${escapeHtml(document.category)}</span>
              <span>${escapeHtml(date)}</span>
            </div>
            <h3 class="article-title">${escapeHtml(document.title)}</h3>
            <p class="article-excerpt">${escapeHtml(document.description)}</p>
            <a class="article-link" href="${escapeHtml(articleUrl)}">${label} <span aria-hidden="true">→</span></a>
          </article>`;
      }).join('');

      const blogArticles = documents.filter((document) => document.category === 'Blog');
      const researchArticles = documents.filter((document) => document.category === 'Research');
      const additionalResearch = researchArticles.filter(
        (document) => document.title !== 'The Vibe-Coding Pre-Flight Checklist'
      );

      if (articlesGrid && blogArticles.length) {
        articlesGrid.innerHTML = renderCards(blogArticles);
      }
      if (researchArticlesGrid && additionalResearch.length) {
        researchArticlesGrid.insertAdjacentHTML('beforeend', renderCards(additionalResearch));
      }
    })
    .catch(() => {
      // Keep the curated articles already rendered in the page.
    });
})();
