#!/usr/bin/env python3
"""
code_terms.py -- reproducible term coding for the Project 240 Labor Law 240(1) corpus study.

Re-run:  python3 -I code_terms.py            (writes coded-opinions.csv + tables.json next to this file)

Inputs (all read-only):
  A. frozen corpus set   $P240_FROZEN/{authorities,passages}.ndjson  (appellate decisions and holding passages)
  B. second decision set $P240_SET_B/*.json
  C. Midpage texts       $P240_TEXTS/*.txt   (first line = JSON metadata, rest = text)
  The input sets are not published here (they hold licensed opinion text). coded-opinions.csv is the output.
  Trial-court order summaries were coded in an earlier run; they are left out of this public copy.

Unit of analysis = one decision.  A and B are merged on midpage_opinion_id/authority_id (passages unioned).
text_kind tells you what was searched: 'passages' (excerpted holding passages, so absence != absence
from the opinion), 'full' (whole opinion), 'excerpt' (term-bearing paragraphs copied verbatim from a
full text that was read in full), 'summary' (model-written summary; never verbatim court language).

Coding (per decision):
  t_absolute     absolute liability / absolutely liable / absolute duty / liability ... "absolute"
  t_strict       strict liability / strictly liable
  t_nondelegable nondelegable / non-delegable
  t_nofault      without regard to fault|negligence|care / regardless of fault|negligence / no-fault
  t_compneg      contributory|comparative negligence|fault ... (is) not / no ... defense (same sentence)
  For every absolute/strict hit, the occurrence is classed:
     q_tight   : the term (<= 4 words) sits alone inside quotation marks, e.g. "absolute liability", "absolute"
     q_long    : the term sits inside a longer quotation (quoted from a prior case / statute memo)
     flat      : not inside quotation marks
  Decision-level quote_mode = 'tight' if any q_tight, else 'long' if any q_long, else 'flat' (if any hit).
  tight_cited : a q_tight occurrence followed within 120 chars by a reporter citation -> the "scare quote"
                is actually a pinpointed quotation from precedent (Blake 1 NY3d 280, 287 pattern).
  hedge       : hedge language within the same sentence or the next sentence: so-called, misnomer,
                not absolute in the sense, does not mean, not ... insurer, not every (fall|accident|worker),
                absolute ... only (if|where|when), "not ... per se", "only where/when there is a violation".
  co_nondeleg : an absolute/strict hit and the word non-delegable in the same or next sentence (co-occurrence,
                e.g. "a nondelegable duty and absolute liability"; conjunction, NOT necessarily equation)
  eq_nondeleg : 'non-delegable sense' -- absolute/strict tied to liability irrespective/regardless/even if of
                control, supervision, direction, independent contractor (Allen/Rocovich/Long usage)
  eq_nofault  : 'no-fault sense' -- absolute/strict tied to without-regard-to-fault, contributory/comparative
                negligence/fault, plaintiff's own negligence, culpable conduct, 'care or lack of it'
                (same or next sentence). A decision can carry both senses.
"""
import csv, glob, json, os, re, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
FROZEN = os.environ.get('P240_FROZEN', os.path.join(HERE, 'inputs', 'frozen'))
SILO = os.environ.get('P240_SET_B', os.path.join(HERE, 'inputs', 'set-b'))
TEXTS = os.environ.get('P240_TEXTS', os.path.join(HERE, 'inputs', 'texts'))

Q_OPEN = '"“'
Q_CLOSE = '"”'
QCHARS = '"“”'

RX = {
    't_absolute': re.compile(r"\babsolute(?:ly)?\s+(?:and\s+\w+\s+|\w+\s+){0,2}(?:liab\w*|duty|duties|responsib\w*)"
                             r"|\b(?:liability|duty)\s+(?:\w+\s+){0,6}?is\s+absolute\b"
                             r"|\b(?:liab\w*|duty)\W{0,3}(?:\w+\W+){0,3}?[\"“]?absolute(?:ly)?[\"”]?(?=\W)"
                             r"|[\"“]absolute(?:ly)?[\"”]", re.I),
    't_strict': re.compile(r"\bstrict(?:ly)?\s+(?:and\s+\w+\s+)?liab\w*|[\"“]strict[\"”]", re.I),
    't_nondelegable': re.compile(r"\bnon-?\s?delegable\b", re.I),
    't_nofault': re.compile(r"without\s+regard\s+to\s+(?:\w+\s+){0,3}(?:fault|negligence|care)"
                            r"|regardless\s+of\s+(?:\w+\s+){0,3}(?:fault|negligence)|\bno-fault\b", re.I),
    't_compneg': re.compile(r"(?:contributory|comparative)\s+(?:negligence|fault)[^.;]{0,120}?\b(?:not|no)\b[^.;]{0,25}?defen[cs]e"
                            r"|(?:not|no)\s+(?:a\s+)?defen[cs]e[^.;]{0,60}?(?:contributory|comparative)\s+(?:negligence|fault)", re.I),
}
HEDGE = re.compile(r"so-called|misnomer|not\s+absolute\s+in\s+the\s+sense|does\s+not\s+mean|not\s+mean\s+that"
                   r"|not\s+(?:\w+\s+){0,3}insurer|not\s+every\s+(?:\w+\s+){0,2}(?:fall|accident|worker|injur)"
                   r"|absolute\w*\W+(?:\w+\W+){0,12}only\s+(?:if|where|when)|only\s+(?:if|where|when)\s+(?:there\s+is\s+)?(?:a\s+)?violation"
                   r"|not\s+(?:\w+\s+){0,2}per\s+se|merely\s+(?:\w+\s+){0,3}emphasi|overliteral|over-literal|not\W+(?:\w+\W+){0,4}impose\s+absolute", re.I)
NOFAULT_CTX = re.compile(RX['t_nofault'].pattern + r"|(?:contributory|comparative)\s+(?:negligence|fault)|culpable\s+conduct"
                         r"|plaintiff'?s?\s+(?:own\s+)?negligence|own\s+negligence|care\s+or\s+lack", re.I)
# 'non-delegable sense': absolute/strict tied to who is liable irrespective of control/supervision/independent contractor
NONDELEG_SENSE = re.compile(r"(?:irrespective|regardless|without\s+regard|despite|even\s+(?:if|though|where)|whether\s+or\s+not|notwithstanding)"
                            r"[^.;]{0,140}?(?:control|supervis|direct(?:ed|ion)|independent\s+contractor|deleg)"
                            r"|non-?\s?delegable[^.;]{0,60}?(?:nature|character)|vicarious", re.I)
CITE = re.compile(r"\b\d+\s+(?:N\.?\s?Y\.?\s?(?:2d|3d)?|A\.?D\.?\s?(?:2d|3d)?|App\.?\s?Div\.?|Misc\.?\s?(?:2d|3d)?|NY\d?d|AD\d?d|F\.\s?(?:Supp\.?\s?)?\w*)\s+\d+")
ABBR = re.compile(r"(?:\bv|\bCo|\bCorp|\bInc|\bN\.Y|\bA\.D|\bApp|\bDiv|\bDept|\bSupp|\bMisc|\bSt|\bAssn|\bAssoc|\bConstr|\bDev|\bNo|\bal|\bid|\bMr|\bMs|\bJ|\bp|\bpp|\bsee|\bcf|\be\.g|\bi\.e|\bU\.S|\b[A-Z])\.$")


def sentences(text):
    """Cheap legal sentence splitter: split at . ? ! followed by space+capital/quote/paren, unless abbreviation."""
    out, start = [], 0
    for m in re.finditer(r"[.?!][\"”)\]]*\s+(?=[A-Z\"“(\[])", text):
        seg_end = m.end()
        prefix = text[start:m.start() + 1]
        if ABBR.search(prefix[-12:]):
            continue
        out.append((start, seg_end))
        start = seg_end
    out.append((start, len(text)))
    return out


def in_quote(para, pos):
    """Return (inside, quote_span_len_words) for character position pos inside paragraph para."""
    if para.lstrip().startswith('>'):
        return True, 99
    opens = [i for i, c in enumerate(para[:pos]) if c in QCHARS]
    if len(opens) % 2 == 0:
        return False, 0
    o = opens[-1]
    nxt = [i for i, c in enumerate(para[pos:], start=pos) if c in QCHARS]
    c = nxt[0] if nxt else len(para)
    return True, len(para[o + 1:c].split())


def code_text(text):
    res = {k: 0 for k in RX}
    res.update(q_tight=0, q_long=0, flat=0, tight_cited=0, hedge=0, co_nondeleg=0, eq_nondeleg=0, eq_nofault=0, snippet='')
    if not text:
        return res
    for k, rx in RX.items():
        res[k] = len(rx.findall(text))
    # occurrence-level coding for absolute / strict
    paras = []
    off = 0
    for p in text.split('\n'):
        paras.append((off, p))
        off += len(p) + 1
    sents = sentences(text)
    snippets = []
    for key in ('t_absolute', 't_strict'):
        for m in RX[key].finditer(text):
            pos = m.start() + (1 if text[m.start()] in QCHARS else 0)
            po, para = max((pp for pp in paras if pp[0] <= pos), key=lambda x: x[0])
            inside, nwords = in_quote(para, pos - po)
            # a bare quoted word such as "absolute" counts as tight quote
            if text[m.start()] in QCHARS or (inside and nwords <= 4):
                res['q_tight'] += 1
                tail = text[m.end():m.end() + 160]
                if CITE.search(tail):
                    res['tight_cited'] += 1
            elif inside:
                res['q_long'] += 1
            else:
                res['flat'] += 1
            si = next((i for i, (a, b) in enumerate(sents) if a <= pos < b), len(sents) - 1)
            ctx = text[sents[max(si - 1, 0)][0]:sents[min(si + 1, len(sents) - 1)][1]]
            here = text[sents[si][0]:sents[min(si + 1, len(sents) - 1)][1]]
            if HEDGE.search(here):
                res['hedge'] += 1
            if RX['t_nondelegable'].search(here):
                res['co_nondeleg'] += 1
            if NONDELEG_SENSE.search(here):
                res['eq_nondeleg'] += 1
            if NOFAULT_CTX.search(here):
                res['eq_nofault'] += 1
            if len(snippets) < 2:
                snippets.append(re.sub(r"\s+", " ", text[max(sents[si][0], m.start() - 220):min(sents[si][1], m.end() + 220)]))
    res['snippet'] = ' || '.join(snippets)[:600]
    return res


def level_of(court):
    c = (court or '').lower()
    if 'court of appeals' in c and 'circuit' not in c or c.strip() in ('n.y.',):
        return 'CoA', ''
    if 'appellate term' in c:
        return 'Trial', 'AppTerm'
    if 'app. div' in c or 'appellate division' in c or 'a.d.' in c:
        for n, w in (('1', 'first'), ('2', 'second'), ('3', 'third'), ('4', 'fourth')):
            if w in c or f'{n}d dep' in c or f'{n}th dep' in c or f'{n}st dep' in c or f'{n}rd dep' in c:
                return 'AD', n
        return 'AD', '?'
    if 'claims' in c or 'ct. cl' in c:
        return 'Trial', 'CtCl'
    if 'cir' in c or 'd.n.y' in c or 'district' in c or 'f.' in c.split() or 'federal' in c:
        return 'Federal', ''
    if 'sup' in c or 'misc' in c or 'supreme court' in c or 'civ' in c or 'county' in c or 'city' in c:
        return 'Trial', 'Sup/Misc'
    return 'Other', ''


def load_local():
    recs = {}
    # A. frozen
    A = {}
    for l in open(os.path.join(FROZEN, 'authorities.ndjson')):
        a = json.loads(l)
        A[a['authority_id']] = a
    P = collections.defaultdict(list)
    for l in open(os.path.join(FROZEN, 'passages.ndjson')):
        p = json.loads(l)
        P[p['authority_id']].append(p['quote_exact'])
    for aid, a in A.items():
        key = str(a.get('midpage_opinion_id') or aid)
        lv, dp = level_of(a.get('court'))
        recs[key] = dict(id=key, source='frozen', case=a.get('caption'), cite=a.get('primary_citation'),
                         court=a.get('court'), level=lv, dept=a.get('department') or dp,
                         year=a.get('decision_year'), url=(a.get('source_urls') or [''])[0] if isinstance(a.get('source_urls'), list) else '',
                         text_kind='passages', passages=set(P.get(aid, [])), s240=True)
    # B. ic_241_6
    for f in glob.glob(os.path.join(SILO, '*.json')):
        d = json.load(open(f))
        key = str(d.get('midpage_opinion_id') or d.get('authority_id'))
        ps = {p.get('quote_exact', '') for p in d.get('passages', [])}
        if key in recs:
            recs[key]['passages'] |= ps
            recs[key]['source'] = 'frozen+ic2416'
            continue
        lv, dp = level_of(d.get('court'))
        recs[key] = dict(id=key, source='ic2416', case=d.get('caption'), cite=d.get('citation'), court=d.get('court'),
                         level=lv, dept=d.get('department') or dp, year=d.get('decision_year'),
                         url=f"https://app.midpage.ai/document/{key}", text_kind='passages', passages=ps, s240=None)
    for r in recs.values():
        r['text'] = '\n'.join(sorted(r.pop('passages')))
        if r['s240'] is None:
            r['s240'] = bool(re.search(r"240\s*\(?1\)?|scaffold\s+law", r['text'], re.I))
    return list(recs.values())


def load_texts():
    out = []
    for f in sorted(glob.glob(os.path.join(TEXTS, '*.txt'))):
        raw = open(f, encoding='utf-8').read()
        head, _, body = raw.partition('\n')
        m = json.loads(head)
        lv, dp = level_of(m.get('court', ''))
        if not m.get('level'):
            m['level'] = lv
        if not m.get('dept') and dp:
            m['dept'] = dp
        m['sample'] = m.get('sample', 'neutral')
        # biased (term/boilerplate-search) samples get their own source key so they never enter share tables
        m['source'] = 'midpage' if m['sample'] == 'neutral' else 'midpage_biased'
        m['text'] = '' if body.strip().startswith('NO-TERM') else body
        m.setdefault('text_kind', 'excerpt')
        m['s240'] = bool(m.get('s240', True))
        out.append(m)
    return out



FIELDS = ['id', 'source', 'sample', 'text_kind', 'case', 'cite', 'court', 'level', 'dept', 'year', 'decade', 'url', 's240',
          't_absolute', 't_strict', 't_nondelegable', 't_nofault', 't_compneg', 'q_tight', 'tight_cited', 'q_long', 'flat',
          'quote_mode', 'hedge', 'co_nondeleg', 'eq_nondeleg', 'eq_nofault', 'snippet']


def main():
    rows = load_local() + load_texts()
    coded = []
    for r in rows:
        c = code_text(r.get('text', ''))
        r.update(c)
        y = r.get('year')
        r['decade'] = f"{int(y)//10*10}s" if y else 'unknown'
        hits = c['q_tight'] + c['q_long'] + c['flat']
        r['quote_mode'] = ('tight' if c['q_tight'] else 'long' if c['q_long'] else 'flat') if hits else ''
        coded.append({k: r.get(k, '') for k in FIELDS})
    with open(os.path.join(HERE, 'coded-opinions.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(coded)
    # tables
    T = collections.defaultdict(lambda: collections.Counter())
    for r in coded:
        if not r['s240']:
            continue
        lvl = r['level'] + (('-' + str(r['dept'])) if r['level'] == 'AD' else '')
        for grp in {(r['source'], r['decade'], r['level']), (r['source'], r['decade'], lvl), (r['source'], 'ALL', r['level'])}:
            t = T['|'.join(map(str, grp))]
            t['n'] += 1
            for k in ('t_absolute', 't_strict', 't_nondelegable', 't_nofault', 't_compneg'):
                t[k] += 1 if r[k] else 0
            t['abs_or_strict'] += 1 if (r['t_absolute'] or r['t_strict']) else 0
            t['mode_tight'] += r['quote_mode'] == 'tight'
            t['tight_cited'] += 1 if r['tight_cited'] else 0
            t['mode_long'] += r['quote_mode'] == 'long'
            t['mode_flat'] += r['quote_mode'] == 'flat'
            t['hedge'] += 1 if r['hedge'] else 0
            t['co_nondeleg'] += 1 if r['co_nondeleg'] else 0
            t['eq_nondeleg'] += 1 if r['eq_nondeleg'] else 0
            t['eq_nofault'] += 1 if r['eq_nofault'] else 0
    json.dump({k: dict(v) for k, v in sorted(T.items())}, open(os.path.join(HERE, 'tables.json'), 'w'), indent=1)
    print(f"coded {len(coded)} decisions -> coded-opinions.csv, tables.json")


if __name__ == '__main__':
    main()
