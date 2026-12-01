import React, { useEffect, useMemo, useRef, useState } from 'react';
import { BookOpen, Code2, Compass, FileCheck2, Radio, Search, Sparkles, X } from 'lucide-react';
import { api } from '../../api/client';
import { PARSONS_ACTIVITIES } from '../../data/parsonsActivities';
import { useLanguage } from '../../i18n/LanguageContext';
import type { GlobalSearchResultItem } from '../../types';
import { MISCONCEPTION_CATALOG } from '../../utils/pedagogyStore';
import { MathBlock } from '../Math/MathBlock';

interface GlobalSearchDialogProps {
  open: boolean;
  onClose: () => void;
  onSelectLesson: (lessonId: string) => void;
  onSelectChallenge: (kind: 'exercise' | 'capstone', challengeId: string) => void;
  onSelectParsons: () => void;
  onSelectExam: () => void;
  onSelectRadar: () => void;
}

export const GlobalSearchDialog: React.FC<GlobalSearchDialogProps> = ({
  open,
  onClose,
  onSelectLesson,
  onSelectChallenge,
  onSelectParsons,
  onSelectExam,
  onSelectRadar,
}) => {
  const { lang, pick, t } = useLanguage();
  const dialogRef = useRef<HTMLDialogElement | null>(null);
  const inputRef = useRef<HTMLInputElement | null>(null);

  const [query, setQuery] = useState<string>('');
  const [serverResults, setServerResults] = useState<GlobalSearchResultItem[]>([]);
  const [loading, setLoading] = useState<boolean>(false);
  const [errorMsg, setErrorMsg] = useState<string>('');
  const [activeIndex, setActiveIndex] = useState<number>(0);

  useEffect(() => {
    const el = dialogRef.current;
    if (!el) return;
    if (open && !el.open) {
      el.showModal();
      setActiveIndex(0);
      queueMicrotask(() => inputRef.current?.focus());
    } else if (!open && el.open) {
      el.close();
    }
  }, [open]);

  // Fallback light-dismiss for browsers without native HTMLDialogElement closedby support (Safari)
  useEffect(() => {
    const el = dialogRef.current;
    if (!el || 'closedBy' in HTMLDialogElement.prototype) return;
    let pressedOutside = false;
    const isOutside = (ev: PointerEvent) => {
      const rect = el.getBoundingClientRect();
      return (
        ev.clientX < rect.left ||
        ev.clientX > rect.right ||
        ev.clientY < rect.top ||
        ev.clientY > rect.bottom
      );
    };
    const onPointerDown = (ev: PointerEvent) => {
      pressedOutside = isOutside(ev);
    };
    const onPointerUp = (ev: PointerEvent) => {
      if (pressedOutside && isOutside(ev) && el.open) {
        el.close('backdrop');
      }
      pressedOutside = false;
    };
    el.addEventListener('pointerdown', onPointerDown);
    el.addEventListener('pointerup', onPointerUp);
    return () => {
      el.removeEventListener('pointerdown', onPointerDown);
      el.removeEventListener('pointerup', onPointerUp);
    };
  }, []);

  useEffect(() => {
    if (!open) return;
    const controller = new AbortController();
    const timer = window.setTimeout(() => {
      setLoading(true);
      setErrorMsg('');
      api
        .searchCurriculum(query.trim(), 20, controller.signal)
        .then((res) => {
          if (!controller.signal.aborted) {
            setServerResults(res.results);
            setActiveIndex(0);
            setLoading(false);
          }
        })
        .catch((err) => {
          if (controller.signal.aborted || (err as { name?: string })?.name === 'AbortError') return;
          setErrorMsg(err instanceof Error ? err.message : String(err));
          setLoading(false);
        });
    }, query.trim() ? 140 : 0);

    return () => {
      window.clearTimeout(timer);
      controller.abort();
    };
  }, [query, open]);

  const localResults = useMemo<GlobalSearchResultItem[]>(() => {
    const tokens = query
      .trim()
      .toLowerCase()
      .split(/\s+/)
      .filter(Boolean);
    if (tokens.length === 0) return [];

    const out: GlobalSearchResultItem[] = [];
    for (const [tag, info] of Object.entries(MISCONCEPTION_CATALOG)) {
      const hay = `${tag} ${info.title.es} ${info.title.en} ${info.summary.es} ${info.summary.en}`.toLowerCase();
      if (tokens.every((tok) => hay.includes(tok))) {
        out.push({
          id: tag,
          kind: 'misconception',
          track_id: 'glossary',
          lesson_id: info.lessonId,
          title: info.title,
          subtitle: info.summary,
          match_in: 'glossary',
          score: 26,
        });
      }
    }

    for (const act of PARSONS_ACTIVITIES) {
      const hay = `${act.id} ${act.trackId} ${act.title.es} ${act.title.en} ${act.prompt.es} ${act.prompt.en}`.toLowerCase();
      if (tokens.every((tok) => hay.includes(tok))) {
        out.push({
          id: act.id,
          kind: 'parsons',
          track_id: act.trackId,
          lesson_id: act.lessonId,
          title: act.title,
          subtitle: act.prompt,
          match_in: act.kind,
          score: 24,
        });
      }
    }
    return out;
  }, [query]);

  const mergedResults = useMemo(() => {
    const combined = [...serverResults, ...localResults];
    combined.sort((a, b) => b.score - a.score);
    return combined.slice(0, 24);
  }, [serverResults, localResults]);

  const handleDialogClose = () => {
    const el = dialogRef.current;
    if (el) {
      el.returnValue = '';
    }
    onClose();
  };

  const activateItem = (item: GlobalSearchResultItem) => {
    dialogRef.current?.close('selected');
    if (item.kind === 'lesson') {
      onSelectLesson(item.lesson_id || item.id);
    } else if (item.kind === 'misconception') {
      onSelectLesson(item.lesson_id || 'pre0-complex-argand');
    } else if (item.kind === 'exercise' || item.kind === 'capstone') {
      onSelectChallenge(item.kind, item.id);
    } else if (item.kind === 'parsons') {
      onSelectParsons();
    } else if (item.kind === 'exam') {
      onSelectExam();
    } else if (item.kind === 'radar') {
      onSelectRadar();
    }
  };

  const handleInputKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (mergedResults.length === 0) return;
    if (e.key === 'ArrowDown') {
      e.preventDefault();
      setActiveIndex((prev) => (prev + 1) % mergedResults.length);
    } else if (e.key === 'ArrowUp') {
      e.preventDefault();
      setActiveIndex((prev) => (prev - 1 + mergedResults.length) % mergedResults.length);
    } else if (e.key === 'Enter') {
      const target = mergedResults[activeIndex];
      if (target) {
        e.preventDefault();
        activateItem(target);
      }
    }
  };

  const kindLabel = (kind: GlobalSearchResultItem['kind']) => {
    switch (kind) {
      case 'lesson':
        return lang === 'es' ? 'Lección' : 'Lesson';
      case 'exercise':
        return lang === 'es' ? 'Ejercicio' : 'Exercise';
      case 'capstone':
        return 'Capstone';
      case 'exam':
        return lang === 'es' ? 'Examen' : 'Exam';
      case 'parsons':
        return 'PRIMM / Parsons';
      case 'misconception':
        return lang === 'es' ? 'Glosario / Trampa' : 'Glossary / Trap';
      case 'radar':
        return 'Radar';
    }
  };

  const renderIcon = (kind: GlobalSearchResultItem['kind']) => {
    switch (kind) {
      case 'lesson':
        return <BookOpen size={15} aria-hidden="true" color="var(--accent)" />;
      case 'exercise':
      case 'capstone':
      case 'parsons':
        return <Code2 size={15} aria-hidden="true" color="var(--emerald)" />;
      case 'exam':
        return <FileCheck2 size={15} aria-hidden="true" color="var(--amber)" />;
      case 'radar':
        return <Radio size={15} aria-hidden="true" color="var(--amber)" />;
      default:
        return <Compass size={15} aria-hidden="true" color="var(--rose)" />;
    }
  };

  return (
    <dialog
      ref={dialogRef}
      className="app-dialog app-dialog-wide search-dialog"
      aria-labelledby="global-search-title"
      {...({ closedby: 'any' } as Record<string, string>)}
      onClose={handleDialogClose}
    >
      <div className="dialog-header">
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <Search size={18} color="var(--accent)" aria-hidden="true" />
          <h1 id="global-search-title" style={{ margin: 0, fontSize: '1.12rem' }}>
            {t('searchDialogTitle')}
          </h1>
        </div>
        <button
          type="button"
          className="icon-btn"
          aria-label={t('closeBtn')}
          onClick={() => dialogRef.current?.close('close')}
        >
          <X size={16} aria-hidden="true" />
        </button>
      </div>

      <div className="dialog-body" style={{ gap: '0.85rem' }}>
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.35rem' }}>
          <label htmlFor="global-search-input" className="visually-hidden">
            {t('searchInputLabel')}
          </label>
          <input
            ref={inputRef}
            id="global-search-input"
            type="search"
            className="search-input"
            autoFocus
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyDown={handleInputKeyDown}
            placeholder={t('searchDialogPlaceholder')}
            style={{ width: '100%', minWidth: 0 }}
          />
          <p className="field-hint" style={{ margin: 0 }}>
            {t('searchEmptyHint')}
          </p>
        </div>

        {errorMsg && (
          <div role="alert" className="callout-box" style={{ borderColor: 'var(--rose)', color: 'var(--rose)', margin: 0 }}>
            {errorMsg}
          </div>
        )}

        <div
          role="listbox"
          aria-label={t('searchDialogTitle')}
          className="search-results-list"
        >
          {loading && mergedResults.length === 0 && (
            <p style={{ margin: 0, color: 'var(--text-muted)', fontSize: '0.88rem' }}>
              {t('loadingWorkspace')}
            </p>
          )}
          {!loading && mergedResults.length === 0 && (
            <p style={{ margin: 0, color: 'var(--text-muted)', fontSize: '0.88rem' }}>
              {t('searchNoResults')}
            </p>
          )}

          {mergedResults.map((item, idx) => {
            const isActive = idx === activeIndex;
            return (
              <button
                key={`${item.kind}:${item.id}`}
                type="button"
                role="option"
                aria-selected={isActive}
                className={`search-result-btn${isActive ? ' active' : ''}`}
                onMouseEnter={() => setActiveIndex(idx)}
                onClick={() => activateItem(item)}
              >
                <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: '0.5rem', flexWrap: 'wrap' }}>
                  <span style={{ display: 'inline-flex', alignItems: 'center', gap: '0.45rem', fontWeight: 700, fontSize: '0.92rem' }}>
                    {renderIcon(item.kind)}
                    <span>{pick(item.title)}</span>
                  </span>
                  <span style={{ display: 'inline-flex', gap: '0.35rem', alignItems: 'center' }}>
                    {item.match_in === 'equation' && (
                      <span className="mini-tag" style={{ borderColor: 'var(--accent)', color: 'var(--accent)' }}>
                        <Sparkles size={11} aria-hidden="true" /> LaTeX
                      </span>
                    )}
                    <span className="badge-chip">{kindLabel(item.kind)}</span>
                  </span>
                </div>
                <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)', lineHeight: 1.4 }}>
                  {pick(item.subtitle)}
                </span>
                {item.equation && (
                  <div className="search-eq-preview">
                    <MathBlock tex={item.equation} displayMode={false} />
                  </div>
                )}
              </button>
            );
          })}
        </div>
      </div>

      <div className="dialog-footer" style={{ justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap' }}>
        <span style={{ fontSize: '0.78rem', color: 'var(--text-muted)', fontFamily: 'var(--font-mono)' }}>
          {lang === 'es' ? '↑/↓ navegar · Enter abrir · Esc cerrar' : '↑/↓ navigate · Enter open · Esc close'}
        </span>
        <button
          type="button"
          className="btn-secondary"
          onClick={() => dialogRef.current?.close('close')}
        >
          {t('closeBtn')}
        </button>
      </div>
    </dialog>
  );
};
