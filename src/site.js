(() => {
  const $ = selector => document.querySelector(selector);
  document.documentElement.classList.add('js');
  const menu = $('#nav');
  const toggle = $('#toggle');
  const languages = $('.languages');
  function setMenu(open) {
    toggle.setAttribute('aria-expanded', String(open));
    toggle.querySelector('use').setAttribute('href', open ? '#i-close' : '#i-menu');
    menu.classList.toggle('open', open);
  }
  toggle.addEventListener('click', () => setMenu(!menu.classList.contains('open')));
  document.addEventListener('click', e => {
    if (!languages.contains(e.target)) languages.open = false;
    if (!toggle.contains(e.target)) setMenu(false);
  });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    if (languages.open) {
      languages.open = false;
      languages.querySelector('summary').focus();
    }
    if (menu.classList.contains('open')) {
      setMenu(false);
      toggle.focus();
    }
  });
  document.addEventListener('focusin', e => {
    if (!languages.contains(e.target)) languages.open = false;
    if (!menu.contains(e.target) && !toggle.contains(e.target)) setMenu(false);
  });
  const cities = $('#cities');
  if (!cities) return;
  const prev = $('.prev');
  const next = $('.next');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  function updateButtons() {
    prev.disabled = cities.scrollLeft < 2;
    next.disabled = cities.scrollWidth - cities.clientWidth - cities.scrollLeft < 2;
  }
  function move(direction) {
    const step = cities.children[1].offsetLeft - cities.children[0].offsetLeft;
    const visible = Math.max(1, Math.round(cities.clientWidth / step));
    cities.scrollBy({left: step * visible * direction, behavior: reduced.matches ? 'instant' : 'smooth'});
  }
  prev.addEventListener('click', () => move(-1));
  next.addEventListener('click', () => move(1));
  cities.addEventListener('scroll', updateButtons, {passive: true});
  window.addEventListener('resize', updateButtons);
  updateButtons();

  const film = $('#movie');
  if (!film.showModal) return;
  const video = film.querySelector('video');
  const stop = $('#stop');
  for (const dialog of [film, stop]) {
    dialog.querySelector('.close').addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', e => {
      if (e.target === dialog) dialog.close();
    });
  }
  $('#watch').addEventListener('click', e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    video.src = e.currentTarget.href;
    film.showModal();
    video.play().catch(() => { /* Player controls remain available. */ });
  });
  film.addEventListener('close', () => {
    video.pause();
    video.removeAttribute('src');
    video.load();
  });
  cities.addEventListener('click', e => {
    const city = e.target.closest('.city');
    if (!city || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    const name = city.querySelector('strong').textContent;
    const image = stop.querySelector('img');
    image.src = city.href;
    image.alt = image.dataset.alt.replace('{city}', name);
    $('#destination').textContent = name;
    $('.place-label').textContent = [city.querySelector('.num').textContent,
      city.querySelector('.where span').textContent, city.dataset.price].join('  /  ');
    $('.caption p').textContent = city.dataset.note;
    stop.showModal();
  });
})();
