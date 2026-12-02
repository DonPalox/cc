import React from 'react';
import katex from 'katex';
import 'katex/dist/katex.min.css';

interface MathBlockProps {
  tex: string;
  displayMode?: boolean;
}

function escapeHtml(raw: string): string {
  return raw
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

export const MathBlock: React.FC<MathBlockProps> = React.memo(({ tex, displayMode = true }) => {
  const html = React.useMemo(() => {
    try {
      return katex.renderToString(tex, {
        displayMode,
        throwOnError: false,
        strict: false,
        trust: false,
      });
    } catch {
      return escapeHtml(tex);
    }
  }, [tex, displayMode]);

  return (
    <div
      className={displayMode ? 'equation-box' : ''}
      dangerouslySetInnerHTML={{ __html: html }}
    />
  );
});

interface RichTextProps {
  text: string;
  inline?: boolean;
}

/**
 * Renders markdown bold (**...**), italics (*...*), inline code (`...`),
 * display LaTeX ($$...$$), inline LaTeX ($...$), bullet lists (* / -),
 * numbered lists (1. / 1)), headings (###), and line breaks.
 */
export const RichText: React.FC<RichTextProps> = React.memo(({ text, inline = false }) => {
  const content = React.useMemo(() => {
    const renderInline = (line: string, keyPrefix: string) => {
      // Match $$...$$, $...$, `...`, **...**, or *...* (single-asterisk italic without leading/trailing space)
      const regex = /(\$\$[\s\S]+?\$\$|\$[^$\n]+\$|`[^`]+`|\*\*[^*]+\*\*|\*(?!\s)[^*\n]+?(?<!\s)\*)/g;
      const tokens = line.split(regex);
      return tokens.map((tok, i) => {
        if (!tok) return null;
        if (tok.startsWith('$$') && tok.endsWith('$$') && tok.length > 4) {
          const tex = tok.slice(2, -2).trim();
          let html: string;
          try {
            html = katex.renderToString(tex, {
              displayMode: true,
              throwOnError: false,
              strict: false,
              trust: false,
            });
          } catch {
            html = escapeHtml(tex);
          }
          return (
            <span
              key={`${keyPrefix}-${i}`}
              className="equation-box"
              style={{ display: 'block', margin: '0.5rem 0' }}
              dangerouslySetInnerHTML={{ __html: html }}
            />
          );
        }
        if (tok.startsWith('$') && tok.endsWith('$') && tok.length > 2) {
          const tex = tok.slice(1, -1);
          let html: string;
          try {
            html = katex.renderToString(tex, {
              displayMode: false,
              throwOnError: false,
              strict: false,
              trust: false,
            });
          } catch {
            html = escapeHtml(tex);
          }
          return (
            <span
              key={`${keyPrefix}-${i}`}
              dangerouslySetInnerHTML={{ __html: html }}
            />
          );
        }
        if (tok.startsWith('`') && tok.endsWith('`') && tok.length >= 2) {
          return <code key={`${keyPrefix}-${i}`}>{tok.slice(1, -1)}</code>;
        }
        if (tok.startsWith('**') && tok.endsWith('**') && tok.length > 4) {
          return (
            <strong key={`${keyPrefix}-${i}`}>
              {renderInline(tok.slice(2, -2), `${keyPrefix}-${i}-b`)}
            </strong>
          );
        }
        if (tok.startsWith('*') && tok.endsWith('*') && tok.length > 2) {
          return <em key={`${keyPrefix}-${i}`}>{tok.slice(1, -1)}</em>;
        }
        return <React.Fragment key={`${keyPrefix}-${i}`}>{tok}</React.Fragment>;
      });
    };

    if (inline) {
      return <span>{renderInline(text, 'inl')}</span>;
    }

    const paragraphs = text.split(/\n\n+/);

    return (
      <div>
        {paragraphs.map((para, pIdx) => {
          const trimmed = para.trim();
          if (!trimmed) return null;

          if (trimmed.startsWith('$$') && trimmed.endsWith('$$') && trimmed.length > 4) {
            return <MathBlock key={pIdx} tex={trimmed.slice(2, -2).trim()} displayMode />;
          }

          const lines = trimmed.split('\n');
          const isBulletLine = (l: string) => /^(\*|-)\s+/.test(l.trim());
          const isNumberedLine = (l: string) => /^\d+[.)]\s+/.test(l.trim());

          if (lines.every(isBulletLine)) {
            return (
              <ul key={pIdx} style={{ paddingLeft: '1.35rem', margin: '0.5rem 0' }}>
                {lines.map((l, lIdx) => (
                  <li key={lIdx} style={{ marginBottom: '0.35rem' }}>
                    {renderInline(l.trim().replace(/^(\*|-)\s+/, ''), `p${pIdx}-ul${lIdx}`)}
                  </li>
                ))}
              </ul>
            );
          }

          if (lines.every(isNumberedLine)) {
            return (
              <ol key={pIdx} style={{ paddingLeft: '1.35rem', margin: '0.5rem 0' }}>
                {lines.map((l, lIdx) => (
                  <li key={lIdx} style={{ marginBottom: '0.35rem' }}>
                    {renderInline(l.trim().replace(/^\d+[.)]\s+/, ''), `p${pIdx}-ol${lIdx}`)}
                  </li>
                ))}
              </ol>
            );
          }

          if (trimmed.startsWith('### ')) {
            const [firstLine, ...rest] = lines;
            return (
              <React.Fragment key={pIdx}>
                <h4 style={{ marginTop: '1rem', marginBottom: '0.35rem' }}>
                  {renderInline(firstLine.replace(/^###\s+/, ''), `h${pIdx}`)}
                </h4>
                {rest.length > 0 && (
                  <div style={{ margin: '0.4rem 0' }}>
                    {rest.map((rl, rIdx) =>
                      isBulletLine(rl) ? (
                        <div key={rIdx} style={{ paddingLeft: '1rem', marginBottom: '0.25rem' }}>
                          • {renderInline(rl.trim().replace(/^(\*|-)\s+/, ''), `h${pIdx}-b${rIdx}`)}
                        </div>
                      ) : (
                        <p key={rIdx} style={{ margin: '0.35rem 0' }}>
                          {renderInline(rl, `h${pIdx}-r${rIdx}`)}
                        </p>
                      ),
                    )}
                  </div>
                )}
              </React.Fragment>
            );
          }

          return (
            <p key={pIdx} style={{ margin: '0.65rem 0' }}>
              {lines.map((l, lIdx) => (
                <React.Fragment key={lIdx}>
                  {lIdx > 0 && <br />}
                  {renderInline(l, `p${pIdx}-l${lIdx}`)}
                </React.Fragment>
              ))}
            </p>
          );
        })}
      </div>
    );
  }, [text, inline]);

  return content;
});
