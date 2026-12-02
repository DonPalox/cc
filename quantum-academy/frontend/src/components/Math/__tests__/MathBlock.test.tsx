import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { MathBlock, RichText } from '../MathBlock';

describe('MathBlock & RichText', () => {
  it('renders KaTeX equations in display and inline mode', () => {
    const { container } = render(
      <div>
        <MathBlock tex="|0\rangle + |1\rangle" displayMode />
        <MathBlock tex="\alpha^2 + \beta^2 = 1" displayMode={false} />
      </div>,
    );
    expect(container.querySelector('.equation-box .katex')).toBeInTheDocument();
    expect(container.querySelectorAll('.katex').length).toBeGreaterThanOrEqual(2);
  });

  it('renders markdown lists, code, bold, and display math in RichText safely (trust: false)', () => {
    const md = [
      '### Estado de Bell',
      'Calcula **amplitud** con `H |0⟩` e inline $1/\\sqrt{2}$.',
      '* Paso 1\n* Paso 2',
      '$$|\\Phi^+\\rangle = \\frac{|00\\rangle + |11\\rangle}{\\sqrt{2}}$$',
      '$\\htmlClass{evil}{\\href{javascript:alert(1)}{click}}$',
    ].join('\n\n');

    const { container } = render(<RichText text={md} />);
    expect(screen.getByRole('heading', { name: 'Estado de Bell' })).toBeInTheDocument();
    expect(screen.getByText('amplitud').tagName).toBe('STRONG');
    expect(screen.getByText('H |0⟩').tagName).toBe('CODE');
    expect(container.querySelectorAll('ul li')).toHaveLength(2);
    // KaTeX trust: false rejects unsafe \href / javascript: links
    expect(container.querySelector('a[href^="javascript:"]')).toBeNull();
  });
});
