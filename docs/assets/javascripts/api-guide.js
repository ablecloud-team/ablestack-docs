// Read only the catalog shipped with the current Mike version. No connection to Mold.
(() => {
  const topics = {
    vm: '가상머신 VM 게스트 프로세스', volume: '볼륨 디스크', network: '네트워크 Link',
    zone: '영역 데이터센터', cluster: '클러스터', host: '호스트 서버', offering: '오퍼링 사양',
    user: '사용자 키', account: '계정', domain: '도메인', project: '프로젝트',
    iso: '설치 이미지', template: '템플릿 이미지', gpu: '그래픽 장치', securitygroup: '보안 그룹',
    sharedfs: '공유 파일 Silo', bucket: '버킷 오브젝트 Silo', storage: '스토리지',
    backup: '백업 복원 Over', 'disaster-recovery': '재해복구 DR Over',
    'ftctl-service': '장애보호 FT Over', 'kubernetes-service': '쿠버네티스 컨테이너',
    event: '이벤트', webhook: '웹훅', job: '비동기 작업', snapshot: '스냅샷'
  }

  function node(tag, text, css) {
    const el = document.createElement(tag)
    if (text !== undefined) el.textContent = text
    if (css) el.className = css
    return el
  }

  function fields(title, values, extra, request) {
    const box = node('details')
    box.open = request
    const keys = Object.keys(values)
    if (request) keys.sort((a, b) => Number(values[b][1]) - Number(values[a][1]))
    box.append(node('summary', title + ' · ' + keys.length + '개'))
    if (!keys.length) box.append(node('p', '선언된 개별 필드가 없습니다.'))
    for (const name of keys) {
      const v = values[name]
      const row = node('div', undefined, 'api-field')
      row.append(node('code', name), node('span', v[0]))
      if (request && v[1]) row.append(node('strong', '필수'))
      if (request && v[3].length) row.append(node('span', v[3].join(', ')))
      if (extra?.includes(name)) row.append(node('span', '시험 계정의 명령 설명에 없음'))
      const desc = v[request ? 2 : 1]
      if (desc) row.append(node('div', desc.replaceAll('\\n', ' ')))
      box.append(row)
    }
    return box
  }

  function start(root, db) {
    const controls = node('div', undefined, 'api-controls')
    const q = node('input')
    q.type = 'search'
    q.placeholder = '예) 가상머신, 백업, listZones, 이관'
    q.setAttribute('aria-label', '명령 또는 업무 검색')
    function filter(label, options) {
      const el = node('select')
      el.setAttribute('aria-label', label)
      for (const [key, text] of options) el.add(new Option(text, key))
      return el
    }
    const scope = filter('계정에서 발견한 명령', [['', '전체 범위'], ['yes', '시험 계정에 표시'], ['no', '설치 조건 확인']])
    const mode = filter('처리 방식', [['', '전체 방식'], ['async', '비동기'], ['sync', '동기']])
    const count = node('p')
    count.setAttribute('role', 'status')
    const reset = node('button', '초기화')
    reset.type = 'button'
    controls.append(q, scope, mode, reset)
    const results = node('select')
    results.size = 5
    results.setAttribute('aria-label', '검색한 명령 선택')
    const body = node('div', undefined, 'api-definition')
    root.replaceChildren(controls, count, results, body)
    const all = Object.entries(db.commands).map(([name, variants]) => {
      const v = variants[0]
      let keywords = [name, v.group, topics[v.group] || '', v.description]
      if (/import|migration|unmanaged/i.test(name)) keywords.push('이관 이전')
      if (/backup|restore/i.test(name)) keywords.push('백업 복원')
      if (/^.+vnf/i.test(name)) keywords.push('Link')
      if (/gpu/i.test(name)) keywords.push('그래픽 GPU')
      if (/process/i.test(name)) keywords.push('프로세스')
      if (/nic|guestnetwork/i.test(name)) keywords.push('주소 IP 네트워크')
      return {name, v, words: keywords.join(' ').toLowerCase()}
    }).sort((a, b) => a.name.localeCompare(b.name, 'en'))

    function render(name) {
      body.replaceChildren()
      if (!name) return
      const variants = db.commands[name]
      const info = node('div')
      const title = node('strong', name)
      const link = node('a', '바로가기')
      const url = new URL(location.href)
      url.search = ''
      url.searchParams.set('command', name)
      url.hash = 'api-search'
      link.href = url.href
      link.target = '_self'
      info.append(title, link)
      body.append(info)
      function pick(index) {
        const v = variants[index]
        const source = node('a', '소스 선언 보기')
        source.href = 'https://github.com/ablecloud-team/ablestack-cloud/blob/' + db.commit + '/' + v.path + '#L' + v.line
        source.target = '_blank'
        source.rel = 'noopener noreferrer'
        const meta = [v.method, v.asynchronous ? '비동기' : '동기', topics[v.group] || v.group,
          v.observed ? '시험 계정에 표시' : '설치 조건 확인']
        if (v.deprecated) meta.push('사용 중단 예정')
        detail.replaceChildren(node('p', meta.join(' · '), 'api-meta'), node('p', v.description),
          node('p', '선언 역할　' + (v.roles.join(', ') || 'Mold의 역할 규칙 확인')), source,
          fields('요청 인자', v.params, v.extraParams, true),
          fields('응답 필드', db.responses[v.response], v.extraFields, false))
      }
      const detail = node('div')
      const first = Math.max(0, variants.findIndex(v => v.path.includes('/user/')))
      if (variants.length > 1) {
        const choose = filter('소스 선언 선택', variants.map((v, i) => [i, v.path.split('/').pop()]))
        choose.selectedIndex = first
        choose.onchange = () => pick(choose.selectedIndex)
        body.append(choose)
      }
      body.append(detail)
      pick(first)
    }
    function search(preferred) {
      const tokens = q.value.toLowerCase().trim().split(/\s+/)
      const matches = all.filter(({words, v}) => tokens.every(t => words.includes(t)) &&
        (!scope.value || (scope.value === 'yes') === !!v.observed) &&
        (!mode.value || (mode.value === 'async') === v.asynchronous))
      results.replaceChildren(...matches.map(({name}) => new Option(name, name)))
      count.textContent = matches.length ? matches.length.toLocaleString('ko-KR') + '개 명령 · 목록에서 하나를 선택하세요.' : '일치하는 명령이 없습니다. 검색어와 필터를 확인하세요.'
      results.hidden = !matches.length
      if (matches.length) {
        const selected = matches.find(x => x.name === preferred || x.name.toLowerCase() === q.value.toLowerCase())
        results.value = selected?.name || matches[0].name
      }
      render(results.value)
    }
    results.onchange = () => render(results.value)
    q.oninput = mode.onchange = scope.onchange = () => search()
    reset.onclick = () => {
      q.value = scope.value = mode.value = ''
      search('listVirtualMachines')
      q.focus()
    }
    const cmd = new URLSearchParams(location.search).get('command')
    if (cmd && Object.hasOwn(db.commands, cmd)) q.value = cmd
    search(cmd || 'listVirtualMachines')
  }

  async function init() {
    const root = document.querySelector('.api-browser')
    if (!root || root.dataset.ready || location.protocol === 'file:') return
    root.dataset.ready = 'true'
    try {
      const response = await fetch(new URL(root.dataset.catalog, document.baseURI))
      if (!response.ok) throw Error()
      const catalog = await response.json()
      if (root.isConnected) start(root, catalog)
    } catch {
      root.textContent = '목록을 불러오지 못했습니다. 아래 명령 목록 JSON을 확인하세요.'
    }
  }
  if (typeof document$ !== 'undefined') document$.subscribe(init)
  else init()
})()
