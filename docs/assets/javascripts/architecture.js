// Material의 즉시 탐색으로 본문이 바뀔 때도 모바일 표에 원래 열 이름을 표시한다.
document$.subscribe(() => {
  const article = document.querySelector('article:has(.architecture-figure, .release-note, .settings-reference, .api-guide, .gui-guide)')
  if (!article) return

  // Mike 사이트에서는 같은 서버의 Diplo 문서를 열고, 단독 미리보기에서는 공식 주소를 유지한다.
  const base = new URL('../../', location.href)
  if (article.querySelector('.diplo-catalog') && /^https?:$/.test(base.protocol) && base.pathname !== '/') {
    for (const a of article.querySelectorAll('a[href^="https://docs.ablecloud.io/4.0%20Diplo/"]')) {
      const path = a.getAttribute('href').slice('https://docs.ablecloud.io/'.length)
      a.href = new URL('../' + path, base).href
    }
  }

  for (const table of article.querySelectorAll('table')) {
    const headers = table.tHead?.rows[0]?.cells
    if (!headers || !table.tBodies.length) continue
    const rows = Array.from(table.tBodies[0].rows)
    if (rows.some(row => row.cells.length !== headers.length)) continue

    for (const row of rows) {
      Array.from(row.cells).forEach((cell, i) => {
        cell.dataset.column = headers[i].textContent.trim()
      })
    }
    table.dataset.stacked = 'true'
  }
})
