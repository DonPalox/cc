import React, { useEffect, useState } from 'react';
import { RotateCw } from 'lucide-react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type { FlashcardItem, TrackSummary } from '../../types';
import { MathBlock, RichText } from '../Math/MathBlock';

interface FlashcardsDeckProps {
  tracks: TrackSummary[];
  onReviewed?: () => void;
}

export const FlashcardsDeck: React.FC<FlashcardsDeckProps> = ({ tracks, onReviewed }) => {
  const { lang, pick, t } = useLanguage();
  const [cards, setCards] = useState<FlashcardItem[]>([]);
  const [summary, setSummary] = useState<{ total: number; due: number; mastered: number }>({
    total: 0,
    due: 0,
    mastered: 0,
  });
  const [trackFilter, setTrackFilter] = useState<string>('');
  const [dueOnly, setDueOnly] = useState<boolean>(false);
  const [cursor, setCursor] = useState<number>(0);
  const [flipped, setFlipped] = useState<boolean>(false);
  const [submitting, setSubmitting] = useState<boolean>(false);
  const [lastMsg, setLastMsg] = useState<string>('');

  const loadCards = async (tFilter = trackFilter): Promise<FlashcardItem[]> => {
    const res = await api.getFlashcards(tFilter || undefined);
    setCards(res.flashcards);
    setSummary(res.summary);
    return res.flashcards;
  };

  useEffect(() => {
    loadCards();
    setCursor(0);
    setFlipped(false);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [trackFilter]);

  const deck = dueOnly ? cards.filter((c) => c.is_due) : cards;
  const safeIdx = deck.length > 0 ? cursor % deck.length : 0;
  const activeCard = deck[safeIdx] || null;

  const handleRate = async (rating: 1 | 2 | 3 | 4) => {
    if (!activeCard || submitting) return;
    const ratedCardId = activeCard.id;
    setSubmitting(true);
    try {
      const res = await api.reviewFlashcard(ratedCardId, rating);
      const days = res.review.interval_days;
      setLastMsg(
        lang === 'es'
          ? `Programado: próximo repaso en ${days === 0 ? '10 min' : `${days} día(s)`} (EF ${res.review.ease_factor})`
          : `Scheduled: next review in ${days === 0 ? '10 min' : `${days} day(s)`} (EF ${res.review.ease_factor})`,
      );
      setFlipped(false);
      const updatedCards = await loadCards();
      const nextDeck = dueOnly ? updatedCards.filter((c) => c.is_due) : updatedCards;
      const stillInDeck = nextDeck.some((c) => c.id === ratedCardId);
      setCursor(() => {
        if (nextDeck.length === 0) return 0;
        return stillInDeck ? (safeIdx + 1) % nextDeck.length : safeIdx % nextDeck.length;
      });
      onReviewed?.();
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.1rem' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.75rem', alignItems: 'center' }}>
        <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
          <span className="badge-chip">
            {summary.total} {lang === 'es' ? 'tarjetas' : 'cards'}
          </span>
          <span className="impact-pill">
            {summary.due} {lang === 'es' ? 'pendientes hoy' : 'due now'}
          </span>
          <span className="mini-tag">
            {summary.mastered} {lang === 'es' ? 'dominadas' : 'mastered'}
          </span>
        </div>

        <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
          <select
            className="input-field"
            aria-label="Filter flashcards by track"
            value={trackFilter}
            onChange={(e) => setTrackFilter(e.target.value)}
          >
            <option value="">{t('allFilter')}</option>
            {tracks.map((tr) => (
              <option key={tr.id} value={tr.id}>
                {pick(tr.title)}
              </option>
            ))}
          </select>

          <button
            type="button"
            className={dueOnly ? 'btn-primary' : 'btn-secondary'}
            onClick={() => {
              setDueOnly((v) => !v);
              setCursor(0);
              setFlipped(false);
            }}
          >
            {dueOnly ? t('flashcardsDueFilter') : t('flashcardsAllFilter')}
          </button>
        </div>
      </div>

      {lastMsg && (
        <div style={{ fontSize: '0.84rem', color: 'var(--emerald)', fontWeight: 600 }}>
          {lastMsg}
        </div>
      )}

      {activeCard ? (
        <div className="flashcard-stage card-panel">
          <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.5rem', marginBottom: '0.75rem' }}>
            <span className="badge-chip">{activeCard.track_id}</span>
            <span className="mini-tag">
              {safeIdx + 1} / {deck.length}
              {activeCard.review
                ? ` · reps=${activeCard.review.repetitions}, EF=${activeCard.review.ease_factor}`
                : ' · new'}
            </span>
          </div>

          <div style={{ minHeight: '140px', display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: '0.6rem' }}>
            <div style={{ fontSize: '1.1rem', fontWeight: 600 }}>
              <RichText text={pick(activeCard.front)} />
            </div>
            {activeCard.front_tex && <MathBlock tex={activeCard.front_tex} />}
          </div>

          {!flipped ? (
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: '1rem' }}>
              <button
                type="button"
                className="btn-primary"
                onClick={() => setFlipped(true)}
              >
                <RotateCw size={15} />
                {t('flipCardBtn')}
              </button>
              <button
                type="button"
                className="btn-secondary"
                onClick={() => {
                  setCursor((c) => (c + 1) % deck.length);
                  setFlipped(false);
                }}
              >
                {lang === 'es' ? 'Saltar →' : 'Skip →'}
              </button>
            </div>
          ) : (
            <div
              style={{
                marginTop: '1rem',
                paddingTop: '1rem',
                borderTop: '1px solid var(--border-strong)',
                display: 'flex',
                flexDirection: 'column',
                gap: '0.75rem',
              }}
            >
              <div>
                <RichText text={pick(activeCard.back)} />
                {activeCard.back_tex && <MathBlock tex={activeCard.back_tex} />}
              </div>

              <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                <button
                  type="button"
                  className="btn-secondary"
                  style={{ borderColor: 'var(--rose)' }}
                  disabled={submitting}
                  onClick={() => handleRate(1)}
                >
                  1 · {t('rateAgain')}
                </button>
                <button
                  type="button"
                  className="btn-secondary"
                  disabled={submitting}
                  onClick={() => handleRate(2)}
                >
                  2 · {t('rateHard')}
                </button>
                <button
                  type="button"
                  className="btn-primary"
                  disabled={submitting}
                  onClick={() => handleRate(3)}
                >
                  3 · {t('rateGood')}
                </button>
                <button
                  type="button"
                  className="btn-secondary"
                  style={{ borderColor: 'var(--emerald)' }}
                  disabled={submitting}
                  onClick={() => handleRate(4)}
                >
                  4 · {t('rateEasy')}
                </button>
              </div>
            </div>
          )}
        </div>
      ) : (
        <div className="card-panel">
          <p style={{ margin: 0, color: 'var(--emerald)', fontWeight: 600 }}>
            {lang === 'es'
              ? '¡Al día! No quedan tarjetas pendientes en este filtro.'
              : 'All caught up! No cards currently due under this filter.'}
          </p>
        </div>
      )}
    </div>
  );
};
