document.querySelectorAll('.carousel').forEach(carousel => {
  const slides = carousel.querySelector('.slides');
  const images = slides.querySelectorAll('img');
  let index = 0;

  setInterval(() => {
    index = (index + 1) % images.length;
    slides.style.transform = `translateX(-${index * 100}%)`;
  }, 3000); // ✅ 3 seconds
});

