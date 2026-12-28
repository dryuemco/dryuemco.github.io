// Pause and play buttons for the silent clips. Clips stay still when the visitor prefers reduced motion.
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
document.querySelectorAll('.clip').forEach(clip => {
  const video = clip.querySelector('video'), btn = clip.querySelector('button');
  const show = () => {
    clip.classList.toggle('paused', video.paused);
    btn.setAttribute('aria-label', video.paused ? btn.dataset.play : btn.dataset.pause);
  };
  if (still) { video.removeAttribute('autoplay'); video.pause(); }
  btn.addEventListener('click', () => { video.paused ? video.play() : video.pause(); });
  video.addEventListener('play', show);
  video.addEventListener('pause', show);
  show();
});
