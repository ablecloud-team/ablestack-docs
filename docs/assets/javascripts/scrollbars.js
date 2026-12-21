// 캡처 단계에서 문서와 내부 영역을 함께 처리하면 Material의 즉시 탐색 후에도 동작한다.
(() => {
  const timers = new WeakMap()
  const hideDelay = 400

  document.addEventListener('scroll', event => {
    const area = event.target === document ? document.scrollingElement : event.target
    if (!(area instanceof Element)) return

    if (timers.has(area)) {
      clearTimeout(timers.get(area))
    } else {
      area.setAttribute('data-docs-scrolling', '')
    }
    timers.set(area, setTimeout(() => {
      area.removeAttribute('data-docs-scrolling')
      timers.delete(area)
    }, hideDelay))
  }, { capture: true, passive: true })

  document.documentElement.classList.add('docs-scrollbars')
})()
