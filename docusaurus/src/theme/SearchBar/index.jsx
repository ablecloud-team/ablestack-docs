import React, {useEffect, useRef, useState} from 'react';

function searchKey(value) {
  return value.normalize('NFKC').toLowerCase().replace(/[\p{P}\s]+/gu, '');
}

function rankByHeading(hits, query) {
  const phrase = query.trim().toLowerCase();
  const terms = phrase.split(/\s+/u);
  const phraseKey = searchKey(phrase);
  const matchScore = (value = '') => {
    const heading = value.toLowerCase();
    const key = searchKey(heading);
    return (key === phraseKey ? 7 : key.includes(phraseKey) ? 4 : 0) + terms.filter(term => heading.includes(term)).length;
  };
  const score = ({title, label}) => Math.max(matchScore(title), matchScore(label));
  const unique = [...new Map(hits.map(hit => [hit.url, hit])).values()];
  return unique.sort((a, b) => score(b) - score(a)).slice(0, 8);
}

export default function SearchBar() {
  const dialog = useRef(null);
  const input = useRef(null);
  const search = useRef(null);
  const bookTitles = useRef(null);
  const [query, setQuery] = useState('');
  const [matches, setMatches] = useState([]);
  const [status, setStatus] = useState('');

  function openSearch() {
    dialog.current.showModal();
    input.current.focus();
  }

  useEffect(() => {
    function shortcut(event) {
      if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k' && !dialog.current.open) {
        event.preventDefault();
        openSearch();
      }
    }
    window.addEventListener('keydown', shortcut);
    return () => window.removeEventListener('keydown', shortcut);
  }, []);

  useEffect(() => {
    if (!query.trim()) {
      setMatches([]);
      setStatus('');
      return;
    }
    let cancelled = false;
    setMatches([]);
    setStatus('검색 중…');
    const timer = setTimeout(async () => {
      try {
        search.current ??= window.loadMoldSearch();
        bookTitles.current ??= fetch('/guide-search-titles.json').then(response => response.ok ? response.json() : []).catch(() => []);
        const [pagefind, titles] = await Promise.all([search.current, bookTitles.current]);
        const response = await pagefind.search(query.trim());
        const pages = await Promise.all(response.results.slice(0, 8).map(({data}) => data()));
        if (cancelled) return;
        const hits = pages.flatMap(page => page.sub_results?.length ? page.sub_results : [{...page, title: page.meta.title}]);
        const key = searchKey(query);
        const titlesFound = key ? titles
          .filter(({title, label}) => searchKey(title).includes(key) || searchKey(label).includes(key))
          .map(result => searchKey(result.label) === key && searchKey(result.title) !== key
            ? {...result, title: `${result.label} · ${result.title}`}
            : result) : [];
        const results = rankByHeading([...hits, ...titlesFound], query);
        setMatches(results);
        setStatus(results.length ? `검색 결과 ${results.length}개` : '검색 결과가 없습니다.');
      } catch {
        search.current = null;
        if (!cancelled) setStatus('검색을 불러오지 못했습니다. 빌드된 미리보기에서 다시 시도해 주세요.');
      }
    }, 180);
    return () => { cancelled = true; clearTimeout(timer); };
  }, [query]);

  return (
    <>
      <button type="button" className="guide-search-trigger" onClick={openSearch} aria-label="문서 검색">
        <i className="guide-search-icon" aria-hidden="true" /><span>문서 검색</span><kbd>Ctrl/⌘ K</kbd>
      </button>
      <dialog className="guide-search-dialog" ref={dialog} aria-labelledby="guide-search-title" onClose={() => setQuery('')}>
        <div className="guide-search-heading">
          <label htmlFor="guide-search-input" id="guide-search-title">Diplo 문서 검색</label>
          <button type="button" onClick={() => dialog.current.close()} aria-label="검색 닫기">×</button>
        </div>
        <input id="guide-search-input" ref={input} type="search" autoComplete="off" value={query} onChange={event => setQuery(event.target.value)} placeholder="예: 가상머신, 디스크 오퍼링" />
        <p role="status" aria-live="polite">{status}</p>
        <ul>{matches.map(({url, title}) => <li key={url}><a href={url} onClick={() => dialog.current.close()}>{title}</a></li>)}</ul>
      </dialog>
    </>
  );
}
