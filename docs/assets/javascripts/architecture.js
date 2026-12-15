// Material의 즉시 탐색으로 본문이 바뀔 때도 모바일 표에 원래 열 이름을 표시한다.
document$.subscribe(() => {
  const article = document.querySelector('article:has(.architecture-figure)')
  if (!article) return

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
