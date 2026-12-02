import React, { useEffect, useState } from 'react';
import { ExternalLink, RefreshCw, Sparkles } from 'lucide-react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type { MicroLesson, RadarItem, RadarStatus, TrackSummary } from '../../types';
import { MicroLessonCard } from './MicroLessonCard';

interface RadarViewProps {
  tracks: TrackSummary[];
  isInstructor?: boolean;
}

export const RadarView: React.FC<RadarViewProps> = ({ tracks, isInstructor = true }) => {
  const { lang, pick, t } = useLanguage();
  const [items, setItems] = useState<RadarItem[]>([]);
  const [status, setStatus] = useState<RadarStatus | null>(null);
  const [microLessons, setMicroLessons] = useState<MicroLesson[]>([]);
  const [specFilter, setSpecFilter] = useState<string>('');
  const [sourceFilter, setSourceFilter] = useState<string>('');
  const [search, setSearch] = useState<string>('');
  const [debouncedSearch, setDebouncedSearch] = useState<string>('');
  const [syncing, setSyncing] = useState<boolean>(false);
  const [syncBanner, setSyncBanner] = useState<string>('');
  const [syncError, setSyncError] = useState<boolean>(false);
  const [synthBusyId, setSynthBusyId] = useState<string | null>(null);

  const specTracks = tracks.filter((tr) => tr.category === 'specialization');

  useEffect(() => {
    if (!search) {
      setDebouncedSearch('');
      return;
    }
    const timer = window.setTimeout(() => {
      setDebouncedSearch(search);
    }, 250);
    return () => window.clearTimeout(timer);
  }, [search]);

  const refreshMeta = async (signal?: AbortSignal) => {
    const [statRes, microRes] = await Promise.all([
      api.getRadarStatus(signal),
      api.listMicroLessons(signal),
    ]);
    if (signal?.aborted) return;
    setStatus(statRes);
    setMicroLessons(microRes.micro_lessons);
  };

  const refreshItems = async (q = debouncedSearch, signal?: AbortSignal) => {
    const itemsRes = await api.getRadarItems(
      {
        specialization_id: specFilter || undefined,
        source_type: sourceFilter || undefined,
        search: q || undefined,
      },
      signal,
    );
    if (signal?.aborted) return;
    setItems(itemsRes.items);
  };

  const refreshAll = async () => {
    await Promise.all([refreshItems(debouncedSearch), refreshMeta()]);
  };

  useEffect(() => {
    const controller = new AbortController();
    refreshMeta(controller.signal).catch((err) => {
      if ((err as { name?: string })?.name === 'AbortError' || controller.signal.aborted) return;
      setSyncError(true);
      setSyncBanner(err instanceof Error ? err.message : String(err));
    });
    return () => controller.abort();
  }, []);

  useEffect(() => {
    const controller = new AbortController();
    api
      .getRadarItems(
        {
          specialization_id: specFilter || undefined,
          source_type: sourceFilter || undefined,
          search: debouncedSearch || undefined,
        },
        controller.signal,
      )
      .then((res) => {
        if (!controller.signal.aborted) setItems(res.items);
      })
      .catch((err) => {
        if ((err as { name?: string })?.name === 'AbortError' || controller.signal.aborted) return;
        setItems([]);
      });
    return () => {
      controller.abort();
    };
  }, [specFilter, sourceFilter, debouncedSearch]);

  const handleSync = async () => {
    setSyncing(true);
    setSyncBanner('');
    setSyncError(false);
    try {
      const res = await api.syncRadar();
      setSyncBanner(
        lang === 'es'
          ? `Sincronización (${res.status}): +${res.items_added} nuevos, ${res.items_updated} actualizados.`
          : `Sync (${res.status}): +${res.items_added} added, ${res.items_updated} updated.`,
      );
      await refreshAll();
    } catch (err) {
      setSyncError(true);
      setSyncBanner(err instanceof Error ? err.message : String(err));
    } finally {
      setSyncing(false);
    }
  };

  const handleSynthesize = async (itemId: string) => {
    setSynthBusyId(itemId);
    setSyncError(false);
    try {
      await api.synthesizeItem(itemId);
      await refreshMeta();
    } catch (err) {
      setSyncError(true);
      setSyncBanner(err instanceof Error ? err.message : String(err));
    } finally {
      setSynthBusyId(null);
    }
  };

  const handleDeleteMicroLesson = async (microId: string) => {
    await api.deleteMicroLesson(microId);
    await refreshMeta();
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
      <div className="card-panel">
        <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem', alignItems: 'flex-start' }}>
          <div style={{ maxWidth: '760px' }}>
            <h2 style={{ marginBottom: '0.35rem' }}>{t('radarTitle')}</h2>
            <p style={{ color: 'var(--text-muted)', margin: 0 }}>{t('radarSubtitle')}</p>
          </div>
          {isInstructor && (
            <button
              type="button"
              className="btn-primary"
              onClick={handleSync}
              disabled={syncing}
            >
              <RefreshCw size={15} />
              {syncing ? t('syncingBtn') : t('syncNowBtn')}
            </button>
          )}
        </div>

        <div style={{ display: 'flex', gap: '0.6rem', flexWrap: 'wrap', marginTop: '1rem', fontSize: '0.82rem' }}>
          {status && (
            <>
              <span className="badge-chip">
                {status.total_items} {lang === 'es' ? 'registros en Radar' : 'Radar items'}
              </span>
              <span className="mini-tag">
                {status.ai_enabled
                  ? `${t('aiModeActive')}: ${status.ai_provider}`
                  : t('aiModeLocal')}
              </span>
              {status.latest_sync && (
                <span className="mini-tag">
                  Last sync: {status.latest_sync.finished_at.slice(0, 19).replace('T', ' ')} UTC
                </span>
              )}
            </>
          )}
        </div>
        {syncBanner && (
          <p
            style={{
              marginTop: '0.6rem',
              color: syncError ? 'var(--rose)' : 'var(--emerald)',
              fontWeight: 600,
            }}
          >
            {syncBanner}
          </p>
        )}
      </div>

      {/* Filters */}
      <div className="search-bar">
        <input
          type="search"
          className="input-field"
          placeholder={t('searchPlaceholder')}
          aria-label={t('searchPlaceholder')}
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
        <select
          className="input-field"
          aria-label="Filter by specialization"
          value={specFilter}
          onChange={(e) => setSpecFilter(e.target.value)}
        >
          <option value="">{t('allFilter')} ({specTracks.length} {lang === 'es' ? 'especializaciones' : 'specializations'})</option>
          {specTracks.map((tr) => (
            <option key={tr.id} value={tr.id}>
              {pick(tr.title)}
            </option>
          ))}
        </select>
        <select
          className="input-field"
          aria-label="Filter by source type"
          value={sourceFilter}
          onChange={(e) => setSourceFilter(e.target.value)}
        >
          <option value="">{t('allFilter')} (papers / releases / standards)</option>
          <option value="paper">Papers (arXiv / Nature)</option>
          <option value="release">SDK Releases (GitHub)</option>
          <option value="milestone">Hardware / QEC Milestones</option>
          <option value="standard">NIST Standards</option>
          <option value="blog">Industry Feeds</option>
        </select>
      </div>

      {/* Radar Feed Grid */}
      <div className="radar-grid">
        {items.map((item) => (
          <article key={item.id} className="radar-card">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.5rem' }}>
              <span className="badge-chip">{item.source}</span>
              <span className="impact-pill">Impact {item.impact_score}</span>
            </div>

            <h3 style={{ fontSize: '1.02rem', margin: 0 }}>{item.title}</h3>
            <p style={{ margin: 0, fontSize: '0.88rem', color: 'var(--text-muted)' }}>
              {lang === 'es' ? item.summary_es : item.summary_en}
            </p>

            <div className="tag-row">
              {item.specialization_ids.map((sid) => (
                <span key={sid} className="mini-tag" style={{ color: 'var(--accent)' }}>
                  {sid}
                </span>
              ))}
              {item.tags.slice(0, 4).map((tg) => (
                <span key={tg} className="mini-tag">
                  #{tg}
                </span>
              ))}
            </div>

            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.5rem', marginTop: 'auto', paddingTop: '0.5rem' }}>
              <a href={item.url} target="_blank" rel="noreferrer" style={{ fontSize: '0.82rem' }}>
                {item.published_at} <ExternalLink size={12} style={{ verticalAlign: 'middle' }} />
              </a>
              <button
                type="button"
                className="btn-secondary"
                style={{ padding: '0.4rem 0.75rem', fontSize: '0.82rem' }}
                onClick={() => handleSynthesize(item.id)}
                disabled={synthBusyId === item.id}
              >
                <Sparkles size={14} />
                {synthBusyId === item.id ? t('synthesizingBtn') : t('synthesizeBtn')}
              </button>
            </div>
          </article>
        ))}
      </div>

      {/* Synthesized Micro-Lessons Section */}
      {microLessons.length > 0 && (
        <section style={{ marginTop: '1rem' }}>
          <h3 style={{ marginBottom: '0.75rem' }}>{t('microLessonsTitle')}</h3>
          <div style={{ display: 'grid', gap: '1rem' }}>
            {microLessons.map((ml) => (
              <MicroLessonCard
                key={ml.id}
                ml={ml}
                onDelete={isInstructor ? handleDeleteMicroLesson : undefined}
              />
            ))}
          </div>
        </section>
      )}

      <footer className="footer-note">
        {t('arxivAttribution')}{' '}
        <a href="https://info.arxiv.org/help/api/index.html" target="_blank" rel="noreferrer">
          info.arxiv.org/help/api/index.html
        </a>
      </footer>
    </div>
  );
};
