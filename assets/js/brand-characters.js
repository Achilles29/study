(() => {
 'use strict';
 document.querySelectorAll('[data-brand-story]').forEach(story => {
  const art = story.querySelector('[data-story-art]');
  const title = story.querySelector('[data-story-title]');
  const quote = story.querySelector('[data-story-quote]');
  const buttons = [...story.querySelectorAll('[data-story-choice]')];
  if (!art || !title || !quote) return;
  let latest = 0;
  buttons.forEach(button => {
   button.disabled = false;
   button.addEventListener('click', () => {
    const request = ++latest;
    const next = new Image();
    next.onload = () => {
     if (request !== latest) return;
     art.src = button.dataset.image;
     art.alt = button.dataset.alt;
     art.className = button.dataset.storyChoice === 'all' ? 'is-group' : 'is-solo';
     title.textContent = button.dataset.caption;
     quote.textContent = button.dataset.quote;
     buttons.forEach(b => b.setAttribute('aria-pressed', String(b === button)));
    };
    // Keep the current, readable illustration if a new image cannot load.
    next.src = button.dataset.image;
   });
  });
 });
})();
