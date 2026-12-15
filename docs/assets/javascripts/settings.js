// Material의 즉시 탐색에서도 새로 삽입된 검색 영역에 한 번만 연결한다.
document$.subscribe(() => {
  // 즉시 탐색의 위치 복원과 충돌하지 않도록 설정 키 링크는 브라우저가 직접 연다.
  for (const link of document.querySelectorAll('a[href*="#cfg-"]')) link.target = '_self'

  const finder = document.querySelector('.cfg-finder[hidden]')
  if (!finder) return

  const entries = JSON.parse(finder.querySelector('.cfg-data').dataset.index)
  const compare = new Intl.Collator('en', { sensitivity: 'base' })
  entries.sort((a, b) => compare.compare(a[0], b[0]))
  const input = finder.querySelector('input')
  const filters = [...finder.querySelectorAll('select')]
  const columns = [2, 5, 6]
  const status = finder.querySelector('.cfg-status')
  const results = finder.querySelector('.cfg-results')
  const more = finder.querySelector('button')
  const prefix = location.pathname.endsWith('/changes/') ? '../' : './'
  const normalize = value => value.toLowerCase().replace(/[._/\s-]+/g, '')
  const words = entries.map(row => normalize(row.slice(0, 7).join(' ')))
  let matches = []
  let shown = 0

  filters.forEach((select, i) => {
    const values = new Set(entries.map(row => row[columns[i]]).filter(Boolean))
    for (const value of values) select.add(new Option(value, value))
  })

  function append() {
    const batch = matches.slice(shown, shown + 12)
    for (const [key, name, area, section, path, timing, change, slug, id] of batch) {
      const item = document.createElement('li')
      const a = document.createElement('a')
      const code = document.createElement('code')
      const detail = document.createElement('small')
      code.textContent = key
      a.href = prefix + slug + '/#' + id
      a.target = '_self'
      a.append(code, document.createTextNode(name))
      detail.textContent = [section, ['Mold 글로벌 설정', '이전 키'].includes(area) ? area : path, timing, change].filter(Boolean).join(' · ')
      a.append(detail)
      item.append(a)
      results.append(item)
    }
    shown += batch.length
    more.hidden = shown === matches.length
    status.textContent = shown ? '검색 결과 ' + matches.length.toLocaleString('ko-KR') + '건 중 ' + shown + '건 표시' : '일치하는 설정이 없습니다. 키의 일부만 입력하거나 필터를 해제하세요.'
  }

  function search() {
    const terms = input.value.toLowerCase().trim().split(/\s+/).map(normalize)
    matches = entries.filter((row, i) =>
      terms.every(term => words[i].includes(term)) &&
      filters.every((select, j) => !select.value || row[columns[j]] === select.value)
    )
    const exact = matches.findIndex(row => row[0].toLowerCase() === input.value.trim().toLowerCase())
    if (exact > 0) matches.unshift(...matches.splice(exact, 1))
    results.replaceChildren()
    shown = 0
    append()
  }

  input.addEventListener('input', search)
  filters.forEach(select => select.addEventListener('change', search))
  more.addEventListener('click', append)
  finder.hidden = false
  search()
})
