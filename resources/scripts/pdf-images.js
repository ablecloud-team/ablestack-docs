// Paged.js waits for off-screen screenshots before it can finish pagination.
// Only the PDF exporter loads this script. The website keeps lazy loading.
for (const image of document.querySelectorAll('article img[loading="lazy"]')) {
  image.loading = "eager"
}
