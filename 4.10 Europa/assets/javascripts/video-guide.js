// The catalog and all source URLs are rendered into the page by the Docs build.
(() => {
  function initGuide() {
    const area = document.querySelector('.vg')
    if (!area || area.dataset.ready) return
    area.dataset.ready = 'true'
    const query = area.querySelector('.vg-query input')
    const select = area.querySelector('select')
    const cards = Array.from(area.querySelectorAll('.vg-card'))
    const options = Array.from(area.querySelectorAll('.vg-option'))
    const player = area.querySelector('video')
    const empty = area.querySelector('.vg-empty')
    const count = area.querySelector('.vg-count')
    const stage = area.querySelector('.vg-stage')
    const normalize = text => text.normalize('NFC').toLowerCase().replace(/[.\s_\-·]/g, '')
    const textIndex = cards.map(card => normalize(card.innerText + ' ' +
      Array.from(card.querySelectorAll('.vg-option')).map(a => a.dataset.description + ' ' + a.dataset.note).join(' ')))
    function filter() {
      const terms = query.value.trim().split(/\s+/).map(normalize)
      let result = 0, films = 0
      cards.forEach((card, i) => {
        const show = (!select || !select.value || select.value === card.dataset.section) &&
          terms.every(term => textIndex[i].includes(term))
        card.hidden = !show
        if (show) {
          result++
          films += card.querySelectorAll('.vg-option').length
        }
      })
      count.textContent = result + '개 주제 · 영상 ' + films + '편'
      empty.hidden = result !== 0
    }
    query.addEventListener('input', filter)
    if (select) select.addEventListener('change', filter)
    area.querySelector('.vg-reset').addEventListener('click', () => {
      query.value = ''
      if (select) select.value = ''
      filter()
      query.focus()
    })
    filter()
    if (!player) return
    const choices = area.querySelector('.vg-variants')
    const activeTitle = area.querySelector('.vg-active-title')
    const limit = area.querySelector('.vg-limit')
    const otherLink = area.querySelector('.vg-more')
    const docLink = area.querySelector('.vg-doc')
    const error = document.createElement('p')
    error.hidden = true
    error.setAttribute('role','alert')
    error.className = 'vg-limit'
    stage.append(error)
    player.addEventListener('error', () => {
      error.hidden = false
      error.textContent = '영상을 불러오지 못했습니다. 잠시 후 페이지를 새로고침하세요.'
    })
    const find = id => options.find(a => a.dataset.id === id) || options[0]
    function activate(a, jump, play) {
      const d = a.dataset
      const card = a.closest('.vg-card')
      for (const item of cards) item.classList.toggle('vg-selected', item === card)
      activeTitle.textContent = d.title
      area.querySelector('.vg-meaning').textContent = d.description
      limit.hidden = !d.note
      limit.textContent = d.note
      docLink.href = new URL('../../' + d.doc, location.href).href
      choices.replaceChildren()
      const list = [...card.querySelectorAll('.vg-option')]
      if (list.length > 1) {
        for (const choice of list) {
          const btn = document.createElement('button')
          btn.type = 'button'
          btn.setAttribute('aria-pressed', String(choice === a))
          btn.textContent = choice.textContent
          btn.addEventListener('click', () => {
            if (choice !== a) choose(choice)
          })
          choices.append(btn)
        }
      } else {
        choices.textContent = [d.environment, d.time].filter(Boolean).join(' · ')
      }
      otherLink.hidden = !d.relatedUrl
      if (d.relatedUrl) {
        otherLink.textContent = '함께 보기 · ' + d.relatedTitle
        otherLink.href = d.relatedUrl
      }
      error.hidden = true
      player.pause()
      player.setAttribute('aria-label', [d.title,d.environment].filter(Boolean).join(' · '))
      // Keep the active Mike version (or alias) when moving between clips.
      player.poster = '../media/' + d.id + '.webp'
      player.src = '../media/' + d.id + '.mp4'
      if (jump) stage.scrollIntoView({ block: 'start' })
      if (play) player.play().catch(() => {})
    }
    function choose(a) {
      const url = new URL(location.href)
      url.searchParams.set('v',a.dataset.id)
      url.hash = ''
      history.replaceState(history.state,'',url)
      activate(a,true,true)
    }
    area.querySelector('.vg-grid').addEventListener('click', e => {
      const a = e.target.closest('a')
      if (!a || e.button !== 0 || e.ctrlKey || e.shiftKey || e.altKey || e.metaKey) return
      e.preventDefault()
      choose(a.matches('.vg-option') ? a : a.closest('.vg-card').querySelector('.vg-option'))
    })
    const requested = new URL(location.href).searchParams.get('v')
    activate(find(requested),false,Boolean(requested))
  }
  if (typeof document$ !== 'undefined') document$.subscribe(initGuide)
  else initGuide()
})()
