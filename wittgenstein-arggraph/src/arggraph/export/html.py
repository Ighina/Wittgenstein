"""Interactive, self-contained HTML view of a verified argument graph.

The page embeds all data and needs no server. Cytoscape.js is loaded from a
pinned CDN URL, or from a local `assets/cytoscape.min.js` when
`local_assets=True`.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ..schema import PROPOSITION_TYPES, RELATION_TYPES, STATUSES

CYTOSCAPE_CDN = "https://cdnjs.cloudflare.com/ajax/libs/cytoscape/3.30.2/cytoscape.min.js"

TYPE_COLOURS = {
    "DEFINITION": "#8da0cb", "ASSUMPTION": "#b3b3b3", "BACKGROUND_FACT": "#c9b18f",
    "METHODOLOGICAL_CLAIM": "#66c2a5", "EMPIRICAL_OBSERVATION": "#4daf9c",
    "STATISTICAL_CLAIM": "#a6d854", "THEORETICAL_CLAIM": "#5b8def", "CAUSAL_CLAIM": "#e78ac3",
    "INTERPRETATION": "#ffd92f", "SCOPE_CONDITION": "#e5c494", "CONCLUSION": "#fc8d62",
}
RELATION_COLOURS = {
    "SUPPORTS": "#4c9f70", "ENTAILS": "#2b6cb0", "DEPENDS_ON": "#718096",
    "EVIDENCED_BY": "#2c9c9c", "CONTRADICTS": "#d64545", "UNDERCUTS": "#dd6b20",
    "QUALIFIES": "#b7791f", "INSTANTIATES": "#6b46c1", "GENERALISES": "#b83280",
    "FORMALISES": "#3182ce", "CAUSES": "#975a16",
}
STATUS_COLOURS = {
    "UNVERIFIED": "#a0aec0", "VERIFIED": "#2f9e44", "CONDITIONAL": "#e0a800",
    "INCONSISTENT": "#e8590c", "FAILED": "#c92a2a", "CONTRADICTED": "#9c36b5",
    "UNDETERMINED": "#74828f", "HUMAN_REVIEW_REQUIRED": "#1c7ed6", "ASSUMED": "#868e96",
}
STATUS_LABELS = {"VERIFIED": "supported", "HUMAN_REVIEW_REQUIRED": "human review required"}

_PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Argument graph — __TITLE__</title>
<style>
:root{--bg:#f6f7f9;--panel:#fff;--ink:#1d2330;--muted:#5d6778;--line:#dfe3ea;--accent:#2b5fd9}
*{box-sizing:border-box}html,body{height:100%;margin:0}
body{font:14px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--ink);background:var(--bg);display:grid;grid-template-rows:auto 1fr}
header{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;padding:10px 16px;background:var(--panel);border-bottom:1px solid var(--line)}
header h1{font-size:15px;margin:0;font-weight:650}header .meta{color:var(--muted);font-size:12.5px}
header .sp{flex:1}
button,select,input[type=search]{font:inherit;padding:5px 9px;border:1px solid var(--line);border-radius:6px;background:#fff;color:var(--ink)}
button{cursor:pointer}button:hover{border-color:var(--accent);color:var(--accent)}
main{display:grid;grid-template-columns:minmax(0,1fr) 420px;min-height:0}
#cy{min-height:0;background:#fff;border-right:1px solid var(--line)}
aside{display:grid;grid-template-rows:auto minmax(0,1fr);min-height:0;background:var(--panel)}
.tabs{display:flex;border-bottom:1px solid var(--line)}
.tabs button{flex:1;border:0;border-bottom:2px solid transparent;border-radius:0;padding:9px 6px;background:none;color:var(--muted)}
.tabs button.on{color:var(--accent);border-bottom-color:var(--accent);font-weight:600}
.pane{overflow:auto;padding:14px 16px;display:none}.pane.on{display:block}
h2{font-size:13px;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);margin:16px 0 6px}
h2:first-child{margin-top:0}
.kv{display:grid;grid-template-columns:118px minmax(0,1fr);gap:4px 10px;font-size:13px}
.kv dt{color:var(--muted)}.kv dd{margin:0;overflow-wrap:anywhere}
blockquote{margin:6px 0;padding:8px 10px;background:#f3f5f9;border-left:3px solid var(--accent);border-radius:0 6px 6px 0;font-size:13px;overflow-wrap:anywhere;white-space:pre-wrap}
.chip{display:inline-block;padding:1px 8px;border-radius:10px;font-size:11.5px;font-weight:600;color:#fff;margin:0 4px 4px 0}
.chip.o{color:var(--ink);background:#eef1f6;font-weight:500}
.err{border:1px solid var(--line);border-radius:8px;padding:10px 12px;margin-bottom:10px;cursor:pointer}
.err:hover{border-color:var(--accent)}.err h3{margin:0 0 4px;font-size:13.5px}
.err p{margin:4px 0;font-size:13px}.conf{float:right;font-variant-numeric:tabular-nums;color:var(--muted)}
.filters{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px;align-items:center}
.legend{display:flex;flex-wrap:wrap;gap:4px 10px;font-size:12px;color:var(--muted)}
.legend i{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:4px;vertical-align:-1px}
.legend i.l{border-radius:0;height:3px;width:14px;vertical-align:3px}
.empty{color:var(--muted);font-style:italic}
a.ref{color:var(--accent);cursor:pointer;text-decoration:underline}
@media (max-width:900px){main{grid-template-columns:1fr;grid-template-rows:55vh auto}#cy{border-right:0;border-bottom:1px solid var(--line)}}
</style></head><body>
<header>
  <h1>__TITLE__</h1><span class="meta" id="meta"></span><span class="sp"></span>
  <input type="search" id="q" placeholder="Search quotes…" size="18">
  <select id="colourBy" title="Node fill colour"><option value="type">Fill: proposition type</option><option value="status">Fill: verification status</option></select>
  <select id="fType"><option value="">All types</option></select>
  <select id="fStatus"><option value="">All statuses</option></select>
  <select id="fRoute"><option value="">All routes</option></select>
  <select id="layout"><option value="cose">Layout: force</option><option value="breadthfirst">Layout: layered</option><option value="circle">Layout: circle</option></select>
  <button id="expJson">Export JSON</button><button id="expCsv">Export CSV</button>
</header>
<main>
  <div id="cy"></div>
  <aside>
    <div class="tabs"><button data-t="detail" class="on">Selection</button><button data-t="errors">Predicted errors</button><button data-t="legend">Legend</button></div>
    <div>
      <div class="pane on" id="detail"><p class="empty">Click a node or an edge.</p></div>
      <div class="pane" id="errors"></div>
      <div class="pane" id="legend"></div>
    </div>
  </aside>
</main>
<script type="application/json" id="data">__DATA__</script>
<script src="__CYTOSCAPE__"></script>
<script>
const D = JSON.parse(document.getElementById('data').textContent);
const G = D.graph, C = D.colours, nodesById = {}, edgesById = {};
G.nodes.forEach(n => nodesById[n.node_id] = n); G.edges.forEach(e => edgesById[e.edge_id] = e);
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const statusLabel = s => (D.status_labels[s] || s || '').toLowerCase().replace(/_/g,' ');
const chip = (t, col) => `<span class="chip" style="background:${col}">${esc(t)}</span>`;
const ref = id => `<a class="ref" data-ref="${esc(id)}">${esc(id)}</a>`;
document.getElementById('meta').textContent =
  `${G.nodes.length} nodes · ${G.edges.length} edges · ${D.errors.length} predicted errors · ${D.subtitle}`;
function fill(sel, vals){ const el = document.getElementById(sel); vals.forEach(v => { const o = document.createElement('option'); o.value = v; o.textContent = v; el.appendChild(o); }); }
fill('fType', [...new Set(G.nodes.map(n => n.proposition_type))].sort());
fill('fStatus', [...new Set(G.nodes.map(n => n.status))].sort());
fill('fRoute', [...new Set(G.nodes.map(n => n.verification_route))].sort());
const failing = new Set(['FAILED','INCONSISTENT','CONTRADICTED']);
let cy = null;
if (window.cytoscape) {
  cy = cytoscape({ container: document.getElementById('cy'), wheelSensitivity: 0.25,
    elements: [
      ...G.nodes.map(n => ({ data: { id: n.node_id, label: n.node_id, type: n.proposition_type, status: n.status, route: n.verification_route, err: n.candidate_error ? 1 : 0 } })),
      ...G.edges.map(e => ({ data: { id: e.edge_id, source: e.source, target: e.target, rel: e.relation_type, status: e.status } }))
    ],
    style: [
      { selector: 'node', style: { 'label': 'data(label)', 'font-size': 10, 'color': '#1d2330', 'text-valign': 'center', 'width': 34, 'height': 34,
          'background-color': n => C.type[n.data('type')] || '#ccc', 'border-width': 4, 'border-color': n => C.status[n.data('status')] || '#999' } },
      { selector: 'node[err = 1]', style: { 'shape': 'diamond', 'width': 44, 'height': 44, 'font-weight': 'bold' } },
      { selector: 'edge', style: { 'width': 1.8, 'curve-style': 'bezier', 'target-arrow-shape': 'triangle', 'arrow-scale': 0.9,
          'line-color': e => C.relation[e.data('rel')] || '#999', 'target-arrow-color': e => C.relation[e.data('rel')] || '#999',
          'line-style': e => failing.has(e.data('status')) ? 'dashed' : 'solid', 'opacity': 0.85 } },
      { selector: '.dim', style: { 'opacity': 0.1 } },
      { selector: ':selected', style: { 'overlay-color': '#2b5fd9', 'overlay-opacity': 0.25, 'overlay-padding': 6 } }
    ],
    layout: { name: 'cose', animate: false, nodeRepulsion: 9000, idealEdgeLength: 80, padding: 20 }
  });
  cy.on('tap', 'node', ev => showNode(ev.target.id()));
  cy.on('tap', 'edge', ev => showEdge(ev.target.id()));
} else {
  document.getElementById('cy').innerHTML = '<p style="padding:20px" class="empty">Cytoscape.js could not be loaded (offline?). The selection, error and export panels still work; use the error list to browse.</p>';
}
function applyFilters(){
  if (!cy) return;
  const t = fType.value, s = fStatus.value, r = fRoute.value, q = document.getElementById('q').value.toLowerCase();
  cy.nodes().forEach(n => { const d = nodesById[n.id()];
    const ok = (!t || d.proposition_type === t) && (!s || d.status === s) && (!r || d.verification_route === r) && (!q || (d.span.quote + ' ' + (d.statement||'')).toLowerCase().includes(q));
    n.toggleClass('dim', !ok); });
  cy.edges().forEach(e => e.toggleClass('dim', e.source().hasClass('dim') || e.target().hasClass('dim')));
}
['fType','fStatus','fRoute','q'].forEach(id => document.getElementById(id).addEventListener('input', applyFilters));
document.getElementById('colourBy').addEventListener('change', ev => { if (!cy) return;
  const by = ev.target.value; cy.style().selector('node').style('background-color', n => by === 'type' ? (C.type[n.data('type')]||'#ccc') : (C.status[n.data('status')]||'#999')).update(); });
document.getElementById('layout').addEventListener('change', ev => cy && cy.layout({ name: ev.target.value, animate: false, directed: true, padding: 20, nodeRepulsion: 9000, idealEdgeLength: 80 }).run());
function tab(name){ document.querySelectorAll('.tabs button').forEach(b => b.classList.toggle('on', b.dataset.t === name)); document.querySelectorAll('.pane').forEach(p => p.classList.toggle('on', p.id === name)); }
document.querySelectorAll('.tabs button').forEach(b => b.addEventListener('click', () => tab(b.dataset.t)));
function verification(v){ if (!v) return '<p class="empty">Not verified.</p>';
  return `<dl class="kv"><dt>Verdict</dt><dd>${esc(v.verdict)}</dd><dt>Error likelihood</dt><dd>${v.error_likelihood ?? ''}</dd>` +
    (v.conditions && v.conditions.length ? `<dt>Conditions</dt><dd>${v.conditions.map(esc).join('; ')}</dd>` : '') +
    (v.needed_information ? `<dt>Needs</dt><dd>${esc(v.needed_information)}</dd>` : '') + `</dl><blockquote>${esc(v.rationale)}</blockquote>` +
    (v.lean_candidate ? `<h2>Lean candidate ${esc(v.lean_skeleton_id||'')}</h2><blockquote>${esc(v.lean_candidate)}</blockquote>` : ''); }
function artifacts(ids){ if (!ids || !ids.length) return '<span class="empty">none</span>';
  return ids.map(a => { const x = D.artifacts[a]; return `<span class="chip o" title="${esc(x ? x.detail : '')}">${esc(a)}${x && x.label ? ' · ' + esc(x.label) : ''}</span>`; }).join(''); }
function showNode(id){ const n = nodesById[id]; if (!n) return; tab('detail');
  const inc = G.edges.filter(e => e.target === id), out = G.edges.filter(e => e.source === id);
  detail.innerHTML = `<h2>Node ${esc(id)}</h2>${chip(n.proposition_type, C.type[n.proposition_type])}${chip(statusLabel(n.status), C.status[n.status])}` +
    (n.candidate_error ? chip('predicted error: ' + n.error_category, '#c92a2a') : '') +
    `<blockquote>${esc(n.span.quote)}</blockquote>` + (n.statement ? `<p>${esc(n.statement)}</p>` : '') +
    `<dl class="kv"><dt>Section</dt><dd>${esc(n.span.section)} — ${esc(n.span.section_title||'')}</dd><dt>Offsets</dt><dd>${n.span.start_char ?? '?'}–${n.span.end_char ?? '?'} (${esc(n.span.match)})</dd>` +
    `<dt>Modality</dt><dd>${esc(n.modality)}</dd><dt>Route</dt><dd>${esc(n.verification_route)}</dd><dt>Verifiability</dt><dd>${esc(n.verification_plan ? n.verification_plan.verifiability : '')}</dd>` +
    `<dt>Formalisation</dt><dd>${esc(n.formalisation_status)}</dd><dt>Confidence</dt><dd>${n.confidence}</dd><dt>Extraction note</dt><dd>${esc(n.rationale)}</dd>` +
    (n.missing_context ? `<dt>Missing context</dt><dd>${esc(n.missing_context)}</dd>` : '') + `</dl>` +
    `<h2>Linked equations, figures, tables</h2>${artifacts(n.linked_artifacts)}` +
    `<h2>Verification</h2>${verification(n.verification)}` +
    (n.propagation && n.propagation.length ? `<h2>Propagated effects</h2>` + n.propagation.map(p => `<p>${esc(p.effect)} from ${ref(p.origin)}${p.via_edge ? ' via ' + ref(p.via_edge) : ''}</p>`).join('') : '') +
    `<h2>Relations</h2>` + (inc.concat(out).length ? inc.map(e => `<p>${ref(e.source)} —${esc(e.relation_type)}→ this (${ref(e.edge_id)})</p>`).join('') + out.map(e => `<p>this —${esc(e.relation_type)}→ ${ref(e.target)} (${ref(e.edge_id)})</p>`).join('') : '<p class="empty">none</p>');
  if (cy) { cy.elements().unselect(); cy.getElementById(id).select(); } }
function showEdge(id){ const e = edgesById[id]; if (!e) return; tab('detail');
  const s = nodesById[e.source], t = nodesById[e.target];
  detail.innerHTML = `<h2>Edge ${esc(id)}</h2>${chip(e.relation_type, C.relation[e.relation_type])}${chip(statusLabel(e.status), C.status[e.status])}` +
    `<h2>Source ${ref(e.source)}</h2><blockquote>${esc(s ? s.span.quote : '')}</blockquote><h2>Target ${ref(e.target)}</h2><blockquote>${esc(t ? t.span.quote : '')}</blockquote>` +
    `<dl class="kv"><dt>Relation</dt><dd>${esc(e.relation_type)}</dd><dt>Logical role</dt><dd>${esc(e.logical_role)}</dd><dt>Route</dt><dd>${esc(e.verification_route)}</dd><dt>Confidence</dt><dd>${e.confidence}</dd><dt>Rationale</dt><dd>${esc(e.rationale)}</dd>` +
    (e.justification ? `<dt>Justification</dt><dd>${esc(e.justification)}</dd>` : '') + `</dl><h2>Verdict</h2>${verification(e.verification)}`;
  if (cy) { cy.elements().unselect(); cy.getElementById(id).select(); } }
document.addEventListener('click', ev => { const r = ev.target.closest('[data-ref]'); if (!r) return; const id = r.dataset.ref; id.startsWith('E') ? showEdge(id) : showNode(id); });
function renderErrors(){ const cat = document.getElementById('eCat') ? eCat.value : '', min = document.getElementById('eMin') ? +eMin.value : 0;
  const cats = [...new Set(D.errors.map(e => e.error_category))];
  const list = D.errors.filter(e => (!cat || e.error_category === cat) && e.confidence >= min);
  errors.innerHTML = `<div class="filters"><select id="eCat"><option value="">All categories</option>${cats.map(c => `<option ${c === cat ? 'selected' : ''}>${esc(c)}</option>`).join('')}</select>` +
    `<label>min confidence <input type="range" id="eMin" min="0" max="1" step="0.05" value="${min}"> <span>${min.toFixed(2)}</span></label></div>` +
    (list.length ? list.map(e => `<div class="err" data-ref="${esc((e.node_ids[0] || e.edge_ids[0] || ''))}"><h3><span class="conf">${e.confidence.toFixed(2)}</span>#${e.rank} ${esc(e.error_category)}</h3>` +
      `<p><b>${esc(e.location)}</b></p><p>${esc(e.description)}</p>` + (e.evidence ? `<p><i>Evidence:</i> ${esc(e.evidence)}</p>` : '') + (e.minimal_repair ? `<p><i>Minimal repair:</i> ${esc(e.minimal_repair)}</p>` : '') +
      `<p>${(e.verification_route ? chip(e.verification_route, '#5d6778') : '')}${e.node_ids.concat(e.edge_ids).map(ref).join(' ')}</p></div>`).join('') : '<p class="empty">No predicted errors match. Absence of a predicted error is not proof of correctness.</p>');
  eCat.addEventListener('change', renderErrors); eMin.addEventListener('input', renderErrors); }
renderErrors();
legend.innerHTML = `<h2>Proposition types (fill)</h2><div class="legend">${Object.entries(C.type).map(([k,v]) => `<span><i style="background:${v}"></i>${k}</span>`).join('')}</div>` +
  `<h2>Verification status (border)</h2><div class="legend">${Object.entries(C.status).map(([k,v]) => `<span><i style="background:${v}"></i>${statusLabel(k)}</span>`).join('')}</div>` +
  `<h2>Relation types (edges)</h2><div class="legend">${Object.entries(C.relation).map(([k,v]) => `<span><i class="l" style="background:${v}"></i>${k}</span>`).join('')}</div>` +
  `<p style="font-size:12.5px;color:#5d6778">Diamonds are nodes named in a predicted error. Dashed edges are relations the verifier found failing. Direction is source → target, with support flowing to the target.</p>`;
function download(name, text, mime){ const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], {type: mime})); a.download = name; a.click(); URL.revokeObjectURL(a.href); }
const csvCell = v => '"' + String(v ?? '').replace(/"/g, '""') + '"';
expJson.addEventListener('click', () => download(D.paper_id + '_graph.json', JSON.stringify({graph: G, errors: D.errors}, null, 1), 'application/json'));
expCsv.addEventListener('click', () => { const rows = [['kind','id','type','source','target','section','route','status','verdict','error_likelihood','candidate_error','text','rationale']];
  G.nodes.forEach(n => rows.push(['node', n.node_id, n.proposition_type, '', '', n.span.section, n.verification_route, n.status, n.verdict, n.verification ? n.verification.error_likelihood : '', n.candidate_error, n.span.quote, n.verification ? n.verification.rationale : n.rationale]));
  G.edges.forEach(e => rows.push(['edge', e.edge_id, e.relation_type, e.source, e.target, '', e.verification_route, e.status, e.verdict, e.verification ? e.verification.error_likelihood : '', '', e.rationale, e.verification ? e.verification.rationale : '']));
  D.errors.forEach(e => rows.push(['error', 'rank ' + e.rank, e.error_category, '', '', e.location, e.verification_route, '', '', e.confidence, true, e.description, e.evidence]));
  download(D.paper_id + '_graph.csv', rows.map(r => r.map(csvCell).join(',')).join('\n'), 'text/csv'); });
</script></body></html>
"""


def render_html(graph: dict[str, Any], predictions: dict[str, Any], paper: dict[str, Any] | None,
                out_path: Path, subtitle: str = "", local_assets: bool = False) -> Path:
    artifacts: dict[str, dict[str, str]] = {}
    if paper:
        for f in paper.get("figures", []):
            artifacts[f["figure_id"]] = {"label": f.get("label") or "",
                                         "detail": (f.get("caption") or "")[:300]}
        for t in paper.get("tables", []):
            artifacts[t["table_id"]] = {"label": t.get("label") or "",
                                        "detail": (t.get("caption") or "")[:300]}
        for e in paper.get("equations", []):
            artifacts[e["equation_id"]] = {"label": f"({e['number']})" if e.get("number") else "",
                                           "detail": e["latex"][:300]}
    data = {
        "paper_id": graph["paper_id"],
        "subtitle": subtitle,
        "graph": {"nodes": graph["nodes"], "edges": graph["edges"]},
        "errors": predictions.get("errors", []),
        "artifacts": artifacts,
        "status_labels": STATUS_LABELS,
        "colours": {"type": {k: TYPE_COLOURS[k] for k in PROPOSITION_TYPES},
                    "relation": {k: RELATION_COLOURS[k] for k in RELATION_TYPES},
                    "status": {k: STATUS_COLOURS[k] for k in STATUSES}},
    }
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    title = graph["paper_id"]
    if paper and paper.get("metadata", {}).get("title"):
        title += " · " + str(paper["metadata"]["title"])[:90]
    title = title.replace("&", "&amp;").replace("<", "&lt;")
    page = (_PAGE.replace("__TITLE__", title)
            .replace("__CYTOSCAPE__", "assets/cytoscape.min.js" if local_assets else CYTOSCAPE_CDN)
            .replace("__DATA__", blob))
    out_path.write_text(page, encoding="utf-8")
    return out_path
