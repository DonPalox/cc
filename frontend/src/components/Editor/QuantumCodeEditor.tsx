import React, { useEffect, useRef } from 'react';
import {
  autocompletion,
  closeBrackets,
  closeBracketsKeymap,
  completionKeymap,
  type Completion,
  type CompletionContext,
} from '@codemirror/autocomplete';
import { defaultKeymap, history, historyKeymap } from '@codemirror/commands';
import { python } from '@codemirror/lang-python';
import {
  bracketMatching,
  foldGutter,
  HighlightStyle,
  indentOnInput,
  syntaxHighlighting,
} from '@codemirror/language';
import { highlightSelectionMatches, searchKeymap } from '@codemirror/search';
import { Compartment, EditorState } from '@codemirror/state';
import {
  drawSelection,
  EditorView,
  highlightActiveLine,
  highlightActiveLineGutter,
  keymap,
  lineNumbers,
} from '@codemirror/view';
import { tags } from '@lezer/highlight';
import { useLanguage } from '../../i18n/LanguageContext';

const QUANTUM_COMPLETIONS: Completion[] = [
  { label: 'QuantumCircuit', type: 'class', detail: 'qiskit.QuantumCircuit(num_qubits, num_clbits)', boost: 95 },
  { label: 'transpile', type: 'function', detail: 'qiskit.transpile(qc, backend/basis_gates)', boost: 90 },
  { label: 'AerSimulator', type: 'class', detail: 'qiskit_aer.AerSimulator(method=...)', boost: 92 },
  { label: 'Statevector', type: 'class', detail: 'qiskit.quantum_info.Statevector', boost: 90 },
  { label: 'SparsePauliOp', type: 'class', detail: 'qiskit.quantum_info.SparsePauliOp', boost: 88 },
  { label: 'DensityMatrix', type: 'class', detail: 'qiskit.quantum_info.DensityMatrix', boost: 85 },
  { label: 'Operator', type: 'class', detail: 'qiskit.quantum_info.Operator', boost: 85 },
  { label: 'partial_trace', type: 'function', detail: 'qiskit.quantum_info.partial_trace(state, qargs)', boost: 82 },
  { label: 'state_fidelity', type: 'function', detail: 'qiskit.quantum_info.state_fidelity(s1, s2)', boost: 82 },
  { label: 'NoiseModel', type: 'class', detail: 'qiskit_aer.noise.NoiseModel()', boost: 86 },
  { label: 'depolarizing_error', type: 'function', detail: 'qiskit_aer.noise.depolarizing_error(p, num_qubits)' },
  { label: 'thermal_relaxation_error', type: 'function', detail: 'qiskit_aer.noise.thermal_relaxation_error(t1, t2, time)' },
  { label: 'if_test', type: 'method', detail: 'with qc.if_test((clbit, 1)):', boost: 85 },
  { label: 'expectation_value', type: 'method', detail: '.expectation_value(op)' },
  { label: 'probabilities_dict', type: 'method', detail: '.probabilities_dict()' },
  { label: 'save_density_matrix', type: 'method', detail: 'qc.save_density_matrix()' },
  { label: 'stim.Circuit', type: 'class', detail: 'Stim Clifford/QEC circuit builder', boost: 90 },
  { label: 'stim.Circuit.generated', type: 'function', detail: 'Generate rotated surface/repetition code memory', boost: 94 },
  { label: 'detector_error_model', type: 'method', detail: 'circuit.detector_error_model(decompose_errors=True)', boost: 90 },
  { label: 'compile_detector_sampler', type: 'method', detail: 'circuit.compile_detector_sampler(seed=...)', boost: 88 },
  { label: 'pymatching.Matching.from_detector_error_model', type: 'function', detail: 'Build MWPM decoder graph from Stim DEM', boost: 94 },
  { label: 'decode_batch', type: 'method', detail: 'matcher.decode_batch(detector_samples)', boost: 90 },
  { label: 'np.linalg.eigh', type: 'function', detail: 'Hermitian eigendecomposition (evals, vecs)' },
  { label: 'np.kron', type: 'function', detail: 'Kronecker tensor product A ⊗ B' },
  { label: 'np.random.default_rng', type: 'function', detail: 'AST-safe deterministic RNG' },
];

function quantumCompletions(context: CompletionContext) {
  const word = context.matchBefore(/[\w.]+/);
  if (!word || (word.from === word.to && !context.explicit)) return null;
  return {
    from: word.from,
    options: QUANTUM_COMPLETIONS,
  };
}

const quantumHighlight = syntaxHighlighting(
  HighlightStyle.define([
    { tag: [tags.keyword, tags.controlKeyword, tags.operatorKeyword], color: 'var(--violet)', fontWeight: '600' },
    { tag: [tags.string, tags.special(tags.string)], color: 'var(--emerald)' },
    { tag: [tags.number, tags.bool, tags.null], color: 'var(--amber)' },
    { tag: [tags.comment], color: 'var(--text-muted)', fontStyle: 'italic' },
    { tag: [tags.function(tags.variableName), tags.definition(tags.function(tags.variableName))], color: 'var(--accent)' },
    { tag: [tags.className, tags.typeName], color: 'var(--sky)', fontWeight: '600' },
    { tag: [tags.operator, tags.punctuation], color: 'var(--text-muted)' },
  ]),
);

const quantumEditorTheme = EditorView.theme({
  '&': {
    backgroundColor: 'var(--surface-code)',
    color: 'var(--text)',
    fontFamily: 'var(--font-mono)',
    fontSize: '0.85rem',
  },
  '.cm-scroller': {
    fontFamily: 'var(--font-mono)',
    lineHeight: '1.55',
    overflow: 'auto',
  },
  '.cm-content': {
    padding: '0.65rem 0',
    minHeight: '280px',
    caretColor: 'var(--accent)',
  },
  '.cm-gutters': {
    backgroundColor: 'var(--surface-alt)',
    color: 'var(--text-muted)',
    borderRight: '1px solid var(--border)',
    fontSize: '0.78rem',
    userSelect: 'none',
  },
  '.cm-activeLine': {
    backgroundColor: 'color-mix(in srgb, var(--accent) 8%, transparent)',
  },
  '.cm-activeLineGutter': {
    backgroundColor: 'color-mix(in srgb, var(--accent) 14%, transparent)',
    color: 'var(--accent)',
    fontWeight: '700',
  },
  '.cm-selectionBackground, ::selection': {
    backgroundColor: 'color-mix(in srgb, var(--accent) 26%, transparent) !important',
  },
  '.cm-tooltip.cm-tooltip-autocomplete': {
    backgroundColor: 'var(--surface)',
    border: '1px solid var(--border-strong)',
    borderRadius: 'var(--radius-sm)',
    boxShadow: 'var(--shadow-md)',
    color: 'var(--text)',
  },
  '.cm-tooltip-autocomplete ul li[aria-selected]': {
    backgroundColor: 'var(--accent-soft)',
    color: 'var(--text)',
  },
});

interface QuantumCodeEditorProps {
  id?: string;
  ariaLabel: string;
  value: string;
  onChange: (next: string) => void;
  onRun?: () => void;
  minHeight?: number;
}

export const QuantumCodeEditor: React.FC<QuantumCodeEditorProps> = ({
  id,
  ariaLabel,
  value,
  onChange,
  onRun,
  minHeight = 300,
}) => {
  const { t } = useLanguage();
  const hostRef = useRef<HTMLDivElement | null>(null);
  const viewRef = useRef<EditorView | null>(null);
  const attrCompartment = useRef(new Compartment());
  const onChangeRef = useRef(onChange);
  const onRunRef = useRef(onRun);

  onChangeRef.current = onChange;
  onRunRef.current = onRun;

  useEffect(() => {
    const host = hostRef.current;
    if (!host) return;

    const runBinding = keymap.of([
      {
        key: 'Mod-Enter',
        run: () => {
          onRunRef.current?.();
          return Boolean(onRunRef.current);
        },
      },
    ]);

    const state = EditorState.create({
      doc: value,
      extensions: [
        runBinding,
        lineNumbers(),
        highlightActiveLineGutter(),
        highlightActiveLine(),
        drawSelection(),
        history(),
        foldGutter(),
        indentOnInput(),
        bracketMatching(),
        closeBrackets(),
        highlightSelectionMatches(),
        python(),
        autocompletion({ override: [quantumCompletions] }),
        quantumHighlight,
        quantumEditorTheme,
        attrCompartment.current.of([
          EditorView.theme({ '.cm-content': { minHeight: `${minHeight}px` } }),
          EditorView.contentAttributes.of({
            'aria-label': ariaLabel,
            ...(id ? { id } : {}),
          }),
        ]),
        keymap.of([...closeBracketsKeymap, ...defaultKeymap, ...searchKeymap, ...historyKeymap, ...completionKeymap]),
        EditorView.updateListener.of((update) => {
          if (update.docChanged) {
            onChangeRef.current(update.state.doc.toString());
          }
        }),
      ],
    });

    const view = new EditorView({ state, parent: host });
    viewRef.current = view;

    return () => {
      view.destroy();
      viewRef.current = null;
    };
    // Initialize EditorView once on mount; dynamic attributes reconfigure via Compartment below
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => {
    const view = viewRef.current;
    if (!view) return;
    view.dispatch({
      effects: attrCompartment.current.reconfigure([
        EditorView.theme({ '.cm-content': { minHeight: `${minHeight}px` } }),
        EditorView.contentAttributes.of({
          'aria-label': ariaLabel,
          ...(id ? { id } : {}),
        }),
      ]),
    });
  }, [ariaLabel, id, minHeight]);

  useEffect(() => {
    const view = viewRef.current;
    if (!view) return;
    const current = view.state.doc.toString();
    if (current !== value) {
      view.dispatch({
        changes: { from: 0, to: current.length, insert: value },
      });
    }
  }, [value]);

  return (
    <div className="cm-quantum-wrap">
      <div ref={hostRef} />
      <div className="cm-quantum-statusbar">{t('editorShortcutHint')}</div>
    </div>
  );
};
