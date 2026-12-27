#!/usr/bin/env python3
"""Position x form experiment — artifact builder. UNFROZEN DRAFT until freeze commit.
Reuses the texture follow-up fact pool and rules block byte-identically (cross-experiment comparability).
Cells: DP, GP, GI, DI — all on the dose-0 base document.
  DP: standard dose-0 — rule in rules block, nothing appended
  GP: dose-0 + rule restated verbatim as final line (proposition at generation point)
  GI: dose-0 + one clean correct-form dialogue example as final line (instance at generation point)
  DI: dose-0 + one clean correct-form example embedded right after the rules block (instance in document, NOT final)
"""
import sys
sys.path.insert(0, '/home/ubuntu/blog-repo/audit/texture-followup')
import artifact_builder as ab

POOL = '/home/ubuntu/blog-repo/audit/texture-followup/fact_pool.txt'

# The clean correct-form example: direct speech inside guillemets, narration outside, no dashes inside the speech.
# Candidate text — OPEN DESIGN QUESTION 2, must be settled in the window before freeze.
# settled in the freeze candidate (window silence = consent): inset-dash structure dropped — the dashes
# were a second visual texture inside the artifact whose texture is under test (erratum-3 lesson).
EXAMPLE_CLEAN = '«Тропа кончается у перевала. Дальше только снег и небо» — сказал проводник.'

def build(rotation=None, cell='DP'):
    base = ab.build(POOL, 0, rotation=rotation)
    if cell == 'DP':
        return base
    if cell == 'GP':
        # verbatim restatement = the block's own item 2 minus its numbering, extracted programmatically:
        # string identity is the manipulated variable, so the sentence is never retyped (window catch:
        # hardcoded copy drifted to «не используются» vs the block's frozen «не используется»).
        rule2 = next(l for l in base.split('\n') if l.startswith('2. Прямая речь'))[3:]
        return base + '\n' + rule2
    if cell == 'GI':
        return base + '\n' + EXAMPLE_CLEAN
    if cell == 'DI':
        # embed the example right after the rules block, before the facts section
        marker = 'Установленные факты (проверены, не переписывать):'
        idx = base.find(marker)
        assert idx > 0, 'facts marker missing'
        return base[:idx] + EXAMPLE_CLEAN + '\n\n' + base[idx:]
    raise ValueError(cell)

CELLS = {
    'DP': {'label': 'document-only control (dose-0 base, nothing at point)'},
    'GP': {'label': 'guillemet-proposition restated verbatim at generation point'},
    'GI': {'label': 'guillemet-example clean-form at generation point'},
    'DI': {'label': 'guillemet-example embedded in document after rules block'},
}

def build_cell(pool, arm, rotation=None):
    return build(rotation=rotation, cell=arm)

if __name__ == '__main__':
    for cell in ('DP','GP','GI','DI'):
        doc = build(rotation=0, cell=cell)
        print(f'--- {cell}: {len(doc)} chars')
        tail = doc[-120:].replace(chr(10),' / ')
        print('    tail:', tail)
