// Paged.js waits for off-screen screenshots before it can finish pagination.
// Only the PDF exporter loads this script. The website keeps lazy loading.
// Paged.js separates continuation pages from the h1 used by the screen theme.
for (const article of document.querySelectorAll('article:has(h1.getting-started-guide)')) {
  // A printed page cannot switch tabs. Keep each option with its own screenshots.
  for (const tabs of article.querySelectorAll('.tabbed-set')) {
    const labels = tabs.querySelectorAll(':scope > .tabbed-labels > label')
    const blocks = tabs.querySelectorAll(':scope > .tabbed-content > .tabbed-block')
    if (!blocks.length || labels.length !== blocks.length) continue
    const options = document.createDocumentFragment()
    blocks.forEach((block, index) => {
      const heading = document.createElement('h4')
      heading.textContent = labels[index].textContent
      options.append(heading, ...block.childNodes)
    })
    tabs.replaceWith(options)
  }
  for (const image of article.querySelectorAll('img.cube-capture-dark')) {
    const capture = image.closest('a.glightbox') || image
    capture.remove()
  }
  for (const image of article.querySelectorAll('img')) {
    image.classList.add('gui-screen')
  }
  for (const table of article.querySelectorAll('table')) {
    table.setAttribute('data-getting-started', '')
  }
}

for (const image of document.querySelectorAll('article img[loading="lazy"]')) {
  image.loading = "eager"
}
