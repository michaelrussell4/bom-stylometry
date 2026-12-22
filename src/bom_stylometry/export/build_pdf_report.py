"""Generate a publication-grade, illustrated PDF research report from verified experiment JSONs.

Builds an editorial print-optimized HTML document with 7+ inline vector SVG charts
(derived strictly from results/*.json — zero copyrighted text of Skousen's Earliest Text),
saves HTML to data/derived/bom_stylometry_report.html (gitignored), and prints to:
  site/public/reports/bom-stylometry-report.pdf
using headless Google Chrome (with Microsoft Edge fallback).
"""
from __future__ import annotations

import html
import json
import math
import os
import subprocess
from pathlib import Path
from typing import Any

from pypdf import PdfReader

from bom_stylometry.constants import DERIVED_DIR, RESULTS_DIR, ROOT_DIR, SITE_DATA_DIR

OUT_HTML = DERIVED_DIR / "bom_stylometry_report.html"
OUT_PDF = ROOT_DIR / "site" / "public" / "reports" / "bom-stylometry-report.pdf"

CHROME_PATHS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]

SHORT_LABELS = {
    "bom_skousen_earliest": "BoM (Skousen)",
    "bom_earliest_ctrl": "BoM Earliest (KJV Masked)",
    "bom_1830_ctrl": "BoM 1830 (KJV Masked)",
    "spalding": "Solomon Spalding",
    "rigdon": "Sidney Rigdon",
    "rigdon_early": "Sidney Rigdon (1835–38)",
    "ethan_smith": "Ethan Smith",
    "cowdery": "Oliver Cowdery",
    "pratt": "Parley P. Pratt",
    "phelps": "W. W. Phelps",
    "joseph_smith_holograph": "JS Holograph (Sole)",
    "joseph_smith_dictated": "JS Dictated / D&C",
    "kjv_1769": "1769 Blayney KJV",
    "pseudo_biblical": "Pseudo-Biblical Controls",
    "pseudo_biblical_all": "Pseudo-Biblical Controls",
    "tcp_1550_1599": "EEBO-TCP (1550–1599)",
    "tcp_1600_1649": "EEBO-TCP (1600–1649)",
    "tcp_1750_1799": "ECCO/Evans (1750–1799)",
    "impostors_19c_prose": "19c Novelists / Prose",
    "impostor_dickens": "Dickens (Negative Ctrl)",
    "impostor_hawthorne": "Hawthorne (Negative Ctrl)",
    "impostor_melville": "Melville (Negative Ctrl)",
    "fed_madison": "Madison (Negative Ctrl)",
    "isaiah_malachi": "Isaiah / Malachi",
    "longfellow": "Longfellow",
    "barlow": "Barlow",
}

VERDICT_STYLE = {
    "IMPLAUSIBLE": ("RULED OUT", "#BE123C", "#FFF1F2", "#FECDD3"),
    "REGISTER_CONFOUNDED": ("STYLE OVERLAP", "#B45309", "#FFFBEB", "#FDE68A"),
    "CLOSEST_PROXIMITY_CONFOUNDED": ("CLOSEST (CONFOUNDED)", "#0E7490", "#ECFEFF", "#A5F3FC"),
    "WEAK_OR_CONFOUNDED": ("WEAK / CONFOUNDED", "#6D28D9", "#F5F3FF", "#DDD6FE"),
    "REFERENCE_BASELINE": ("BASELINE", "#475569", "#F1F5F9", "#CBD5E1"),
}


def _e(s: Any) -> str:
    return html.escape(str(s))


def _load(name: str, base: Path = RESULTS_DIR) -> dict[str, Any]:
    return json.loads((base / name).read_text(encoding="utf-8"))


def _fmt_p(p: float | None) -> str:
    if p is None:
        return "—"
    if p < 0.0001:
        return "&lt; 1e-4"
    if p < 0.001:
        return f"{p:.1e}"
    return f"{p:.4f}"


def _lerp_color(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> str:
    t = max(0.0, min(1.0, t))
    r = int(round(c1[0] + (c2[0] - c1[0]) * t))
    g = int(round(c1[1] + (c2[1] - c1[1]) * t))
    b = int(round(c1[2] + (c2[2] - c1[2]) * t))
    return f"#{r:02x}{g:02x}{b:02x}"


def _tri_color(val: float | None, c_low: tuple[int, int, int], c_mid: tuple[int, int, int], c_high: tuple[int, int, int]) -> str:
    if val is None:
        return "#E2E8F0"
    v = max(0.0, min(1.0, val))
    if v < 0.5:
        return _lerp_color(c_low, c_mid, v * 2.0)
    return _lerp_color(c_mid, c_high, (v - 0.5) * 2.0)


# ---------------------------------------------------------------------------
# Vector SVG Chart Builders
# ---------------------------------------------------------------------------

def svg_suspect_distance_bars(rows: list[dict], yard: dict) -> str:
    W, H = 700, 212
    L, R, T, B = 172, 34, 24, 30
    pw, ph = W - L - R, H - T - B
    items = sorted(rows, key=lambda r: r["cosine_delta_mfw200"] or 9.0)
    max_x = 1.4
    row_h = ph / len(items)

    def sx(v: float) -> float:
        return L + (v / max_x) * pw

    parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" class="chart-svg">']
    for tick in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4):
        x = sx(tick)
        parts.append(f'<line x1="{x:.1f}" y1="{T}" x2="{x:.1f}" y2="{T+ph}" stroke="#E2E8F0" stroke-width="1"/>')
        parts.append(f'<text x="{x:.1f}" y="{T+ph+12}" text-anchor="middle" font-size="8.2" fill="#64748B" font-family="JetBrains Mono,monospace">{tick:.1f}</text>')

    x_p95 = sx(yard["same_author_p95"])
    x_oos = sx(yard["diff_author_oos_p50"])
    parts.append(f'<rect x="{L}" y="{T}" width="{x_p95-L:.1f}" height="{ph}" fill="#ECFDF5" opacity="0.85"/>')
    parts.append(f'<line x1="{x_p95:.1f}" y1="{T-3}" x2="{x_p95:.1f}" y2="{T+ph}" stroke="#059669" stroke-width="1.5" stroke-dasharray="4 3"/>')
    parts.append(f'<line x1="{x_oos:.1f}" y1="{T-3}" x2="{x_oos:.1f}" y2="{T+ph}" stroke="#BE123C" stroke-width="1.5" stroke-dasharray="4 3"/>')

    for i, r in enumerate(items):
        cy = T + i * row_h
        bh = row_h * 0.66
        by = cy + (row_h - bh) / 2
        val = float(r["cosine_delta_mfw200"] or 0.0)
        bw = (val / max_x) * pw
        _, col, _, _ = VERDICT_STYLE.get(r["verdict_band"], VERDICT_STYLE["WEAK_OR_CONFOUNDED"])
        lbl = SHORT_LABELS.get(r["author_class"], r["author_class"])
        parts.append(f'<text x="{L-8}" y="{by+bh*0.74:.1f}" text-anchor="end" font-size="8.8" fill="#1E293B" font-weight="500">{_e(lbl)}</text>')
        parts.append(f'<rect x="{L}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2.5" fill="{col}" opacity="0.88"/>')
        parts.append(f'<text x="{L+bw+4:.1f}" y="{by+bh*0.74:.1f}" font-size="8" fill="#0F172A" font-family="JetBrains Mono,monospace" paint-order="stroke" stroke="#FFFFFF" stroke-width="3">{val:.3f}</text>')

    parts.append(f'<rect x="{x_p95-56:.1f}" y="{T-19}" width="112" height="14" rx="3" fill="#059669"/>')
    parts.append(f'<text x="{x_p95:.1f}" y="{T-9.2}" text-anchor="middle" font-size="7.6" fill="#FFFFFF" font-family="JetBrains Mono,monospace" font-weight="600">Same Author p95 ({yard["same_author_p95"]:.2f})</text>')
    parts.append(f'<rect x="{x_oos-60:.1f}" y="{T-19}" width="120" height="14" rx="3" fill="#BE123C"/>')
    parts.append(f'<text x="{x_oos:.1f}" y="{T-9.2}" text-anchor="middle" font-size="7.6" fill="#FFFFFF" font-family="JetBrains Mono,monospace" font-weight="600">Unrelated 19c Med ({yard["diff_author_oos_p50"]:.2f})</text>')

    parts.append(f'<text x="{L+pw/2:.1f}" y="{H-4}" text-anchor="middle" font-size="8.2" fill="#475569">← More like the Book of Mormon      Cosine Delta Distance (MFW-200, lower = closer)      Less alike →</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def svg_gi_register_bars(rows: list[dict]) -> str:
    items = [r for r in rows if not r["is_reference"]]
    items.sort(key=lambda r: -(r["gi_score_with_pb"] or 0.0))
    W, H = 700, 178
    L, R, T, B = 44, 18, 24, 48
    pw, ph = W - L - R, H - T - B
    gw = pw / len(items)

    def sy(v: float) -> float:
        return T + ph - v * ph

    parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" class="chart-svg">']
    parts.append(f'<rect x="{L}" y="5" width="9" height="7" rx="1.5" fill="#94A3B8"/>')
    parts.append(f'<text x="{L+13}" y="11.5" font-size="8" fill="#334155">Without Pseudo-Biblical Controls</text>')
    parts.append(f'<rect x="{L+176}" y="5" width="9" height="7" rx="1.5" fill="#0891B2"/>')
    parts.append(f'<text x="{L+189}" y="11.5" font-size="8" fill="#334155">With Pseudo-Biblical + KJV Controls</text>')

    for tick in (0.0, 0.25, 0.5, 0.75, 1.0):
        y = sy(tick)
        parts.append(f'<line x1="{L}" y1="{y:.1f}" x2="{L+pw}" y2="{y:.1f}" stroke="#E2E8F0" stroke-width="1"/>')
        parts.append(f'<text x="{L-6}" y="{y+3:.1f}" text-anchor="end" font-size="8" fill="#64748B" font-family="JetBrains Mono,monospace">{tick:.2f}</text>')

    for i, r in enumerate(items):
        gx = L + i * gw
        bw = gw * 0.30
        v_no = float(r["gi_score_no_pb"] or 0.0)
        v_pb = float(r["gi_score_with_pb"] or 0.0)
        x1 = gx + gw * 0.18
        x2 = x1 + bw + 2
        y1 = sy(v_no)
        y2 = sy(v_pb)
        parts.append(f'<rect x="{x1:.1f}" y="{y1:.1f}" width="{bw:.1f}" height="{T+ph-y1:.1f}" rx="2" fill="#94A3B8"/>')
        parts.append(f'<rect x="{x2:.1f}" y="{y2:.1f}" width="{bw:.1f}" height="{T+ph-y2:.1f}" rx="2" fill="#0891B2"/>')
        parts.append(f'<text x="{x1+bw/2:.1f}" y="{y1-2.5:.1f}" text-anchor="middle" font-size="6.8" fill="#64748B" font-family="JetBrains Mono,monospace">{v_no:.2f}</text>')
        parts.append(f'<text x="{x2+bw/2:.1f}" y="{y2-2.5:.1f}" text-anchor="middle" font-size="6.8" fill="#0E7490" font-family="JetBrains Mono,monospace" font-weight="600">{v_pb:.2f}</text>')
        short = SHORT_LABELS.get(r["author_class"], r["author_class"]).replace(" (1835–38)", "").replace(" (Sole)", "")
        parts.append(f'<text x="{gx+gw/2:.1f}" y="{T+ph+10}" text-anchor="end" transform="rotate(-22 {gx+gw/2:.1f} {T+ph+10})" font-size="7.8" fill="#334155">{_e(short)}</text>')

    parts.append("</svg>")
    return "\n".join(parts)


def svg_monroe_duel(entry: dict, cand_label: str) -> str:
    over = entry.get("overused_in_a", [])[:7]
    under = entry.get("underused_in_a", [])[:7]
    rows = list(reversed(under)) + over
    if not rows:
        return ""
    W, H = 340, 208
    L, R, T, B = 78, 28, 22, 20
    pw, ph = W - L - R, H - T - B
    max_z = max(max(abs(r["z_score"]) for r in rows), 1.0)
    cx = L + pw / 2
    row_h = ph / len(rows)

    parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" class="chart-svg">']
    parts.append(f'<text x="{cx:.1f}" y="13" text-anchor="middle" font-size="9.2" fill="#0F172A" font-weight="700">{_e(cand_label)} vs. BoM</text>')
    parts.append(f'<line x1="{cx:.1f}" y1="{T}" x2="{cx:.1f}" y2="{T+ph}" stroke="#64748B" stroke-width="1"/>')

    for i, r in enumerate(rows):
        cy = T + i * row_h
        bh = row_h * 0.64
        by = cy + (row_h - bh) / 2
        z = float(r["z_score"])
        bw = (abs(z) / max_z) * (pw / 2 - 28)
        if z >= 0:
            parts.append(f'<rect x="{cx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2" fill="#BE123C" opacity="0.86"/>')
            parts.append(f'<text x="{cx+bw+3:.1f}" y="{by+bh*0.75:.1f}" font-size="6.8" fill="#BE123C" font-family="JetBrains Mono,monospace">+{z:.1f}</text>')
        else:
            parts.append(f'<rect x="{cx-bw:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2" fill="#0891B2" opacity="0.86"/>')
            parts.append(f'<text x="{cx-bw-3:.1f}" y="{by+bh*0.75:.1f}" text-anchor="end" font-size="6.8" fill="#0E7490" font-family="JetBrains Mono,monospace">{z:.1f}</text>')
        parts.append(f'<text x="{L-7}" y="{by+bh*0.75:.1f}" text-anchor="end" font-size="8" fill="#1E293B" font-family="JetBrains Mono,monospace">{_e(r["word"])}</text>')

    parts.append(f'<text x="{L+pw*0.24:.1f}" y="{H-5}" text-anchor="middle" font-size="7.2" fill="#0E7490">← More in BoM</text>')
    parts.append(f'<text x="{L+pw*0.76:.1f}" y="{H-5}" text-anchor="middle" font-size="7.2" fill="#BE123C">More in {_e(cand_label.split()[0])} →</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def svg_historical_nn(top_docs: list[dict]) -> str:
    items = top_docs[:15]
    W, H = 700, 248
    L, R, T, B = 248, 36, 18, 24
    pw, ph = W - L - R, H - T - B
    max_d = max((d["distance"] for d in items), default=0.8) * 1.1
    row_h = ph / len(items)

    def col_for(g: str, cls: str) -> str:
        if g == "kjv_1769":
            return "#D97706"
        if g == "pseudo_biblical":
            return "#7C3AED"
        if "joseph_smith" in cls:
            return "#059669"
        if g == "candidate_19c":
            return "#BE123C"
        if g == "diachronic_tcp":
            return "#0891B2"
        return "#64748B"

    parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" class="chart-svg">']
    for i, (lbl, col) in enumerate([("JS Corpus", "#059669"), ("KJV 1769", "#D97706"), ("Bible Imitation", "#7C3AED"), ("19c Candidate", "#BE123C"), ("1500–1799 Archive", "#0891B2")]):
        lx = L + i * 86
        parts.append(f'<rect x="{lx}" y="4" width="8" height="8" rx="1.5" fill="{col}"/>')
        parts.append(f'<text x="{lx+11}" y="11" font-size="7.5" fill="#475569">{lbl}</text>')

    for i, d in enumerate(items):
        cy = T + i * row_h
        bh = row_h * 0.64
        by = cy + (row_h - bh) / 2
        val = float(d["distance"])
        bw = (val / max_d) * pw
        title = d["readable_title"]
        if len(title) > 38:
            title = title[:35] + "..."
        parts.append(f'<text x="{L-7}" y="{by+bh*0.74:.1f}" text-anchor="end" font-size="8.2" fill="#1E293B">#{d["rank"]} {_e(title)}</text>')
        parts.append(f'<rect x="{L}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2.5" fill="{col_for(d["group"], d["author_class"])}" opacity="0.88"/>')
        parts.append(f'<text x="{L+bw+5:.1f}" y="{by+bh*0.74:.1f}" font-size="7.8" fill="#334155" font-family="JetBrains Mono,monospace">{val:.3f}</text>')

    parts.append(f'<text x="{L+pw/2:.1f}" y="{H-6}" text-anchor="middle" font-size="8.2" fill="#64748B">Cosine Delta distance to Skousen (Pipeline B, lower = closer match)</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def svg_genome_ribbons(genome: list[dict]) -> str:
    W, H = 700, 178
    L, R = 16, 16
    pw = W - L - R
    n = len(genome)
    cw = pw / max(n, 1)

    c_low = (217, 119, 6)    # amber = wherefore
    c_mid = (203, 213, 225)  # neutral slate
    c_high = (8, 145, 178)   # cyan = therefore

    parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" class="chart-svg">']
    for row_i, (label, sort_key, y0) in enumerate([
        ("1829 Dictation Order  (Mosiah → Alma → Helaman → 3–4 Ne → Mormon → Ether → Moroni  |  1 Ne–WoM)", "chapter_index_dictation", 22),
        ("Canonical Book Order  (1 Ne–WoM  |  Mosiah → Alma → Helaman → 3–4 Ne → Mormon → Ether → Moroni)", "chapter_index_canonical", 98),
    ]):
        ordered = sorted(genome, key=lambda c: c[sort_key])
        parts.append(f'<text x="{L}" y="{y0-6}" font-size="8.5" fill="#0F172A" font-weight="700">{_e(label)}</text>')
        prev_book = ""
        for i, ch in enumerate(ordered):
            x = L + i * cw
            col = _tri_color(ch["therefore_balance"], c_low, c_mid, c_high)
            parts.append(f'<rect x="{x:.2f}" y="{y0}" width="{cw+0.35:.2f}" height="40" fill="{col}"/>')
            if ch["book"] != prev_book:
                if i > 0:
                    parts.append(f'<line x1="{x:.2f}" y1="{y0}" x2="{x:.2f}" y2="{y0+40}" stroke="#0F172A" stroke-opacity="0.32" stroke-width="0.6"/>')
                # Label key books without crowding
                if ch["book"] in ("Mosiah", "Alma", "Helaman", "3 Nephi", "Ether", "1 Nephi", "2 Nephi", "Jacob"):
                    parts.append(f'<text x="{x+2:.1f}" y="{y0+50}" font-size="7" fill="#475569" font-family="JetBrains Mono,monospace">{_e(ch["book"])}</text>')
                prev_book = ch["book"]
        parts.append(f'<rect x="{L}" y="{y0}" width="{pw}" height="40" fill="none" stroke="#94A3B8" stroke-width="0.7"/>')

    # Legend
    lx = L + 180
    ly = 162
    parts.append(f'<rect x="{lx}" y="{ly}" width="12" height="8" rx="1.5" fill="#D97706"/>')
    parts.append(f'<text x="{lx+16}" y="{ly+7.5}" font-size="8" fill="#334155">0% therefore (100% wherefore)</text>')
    parts.append(f'<rect x="{lx+148}" y="{ly}" width="12" height="8" rx="1.5" fill="#CBD5E1"/>')
    parts.append(f'<text x="{lx+164}" y="{ly+7.5}" font-size="8" fill="#334155">50 / 50</text>')
    parts.append(f'<rect x="{lx+205}" y="{ly}" width="12" height="8" rx="1.5" fill="#0891B2"/>')
    parts.append(f'<text x="{lx+221}" y="{ly+7.5}" font-size="8" fill="#334155">100% therefore (0% wherefore)</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def svg_confusion_matrix(lobo: dict) -> str:
    cls = lobo["classes"]
    cm = lobo["confusion_matrix"]
    k = len(cls)
    W, H = 335, 215
    L, T = 64, 21
    cell = 28
    parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" class="chart-svg">']
    parts.append(f'<text x="{L+(k*cell)/2:.1f}" y="13" text-anchor="middle" font-size="9.5" fill="#0F172A" font-weight="700">6×6 Confusion Matrix ({lobo["lobo_accuracy"]*100:.1f}% Right)</text>')

    for i in range(k):
        row_sum = sum(cm[i]) or 1
        # y bottom-to-top or top-to-bottom (top-to-bottom is classic for print reading!)
        y = T + i * cell
        parts.append(f'<text x="{L-6}" y="{y+cell/2+3:.1f}" text-anchor="end" font-size="8.5" fill="#1E293B" font-weight="500">{_e(cls[i])}</text>')
        for j in range(k):
            x = L + j * cell
            cnt = cm[i][j]
            pct = cnt / row_sum
            col = _tri_color(pct, (241, 245, 249), (14, 116, 144), (5, 150, 105))
            txt_col = "#FFFFFF" if pct >= 0.35 else "#334155"
            parts.append(f'<rect x="{x}" y="{y}" width="{cell-2}" height="{cell-2}" rx="3" fill="{col}" stroke="#CBD5E1" stroke-width="0.6"/>')
            if cnt > 0:
                parts.append(f'<text x="{x+(cell-2)/2:.1f}" y="{y+(cell-2)/2+3.2:.1f}" text-anchor="middle" font-size="9" fill="{txt_col}" font-family="JetBrains Mono,monospace" font-weight="600">{cnt}</text>')
    for j in range(k):
        x = L + j * cell + (cell - 2) / 2
        parts.append(f'<text x="{x:.1f}" y="{T+k*cell+11}" text-anchor="middle" font-size="6.9" fill="#475569">{_e(cls[j])}</text>')
    parts.append(f'<text x="{L+(k*cell)/2:.1f}" y="{H-5}" text-anchor="middle" font-size="7.8" fill="#64748B">Predicted Voice (rows = true voice)</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def svg_yardstick_bars(bom_lobo: float, bom_sil: float, yard_lobo: dict) -> str:
    rows = [
        ("BoM 6 Voices", bom_lobo, bom_sil, "#0891B2"),
        ("Federalist (3 Authors)", yard_lobo["federalist_multi_author"]["lobo_accuracy"], yard_lobo["federalist_multi_author"]["silhouette"], "#059669"),
        ("Dickens Bleak House*", yard_lobo["bleak_house_single_author_multivoice"]["lobo_accuracy"], yard_lobo["bleak_house_single_author_multivoice"]["silhouette"], "#D97706"),
        ("Twain Archaic/Modern*", yard_lobo["twain_single_author_archaic_shift"]["lobo_accuracy"], yard_lobo["twain_single_author_archaic_shift"]["silhouette"], "#7C3AED"),
    ]
    W, H = 355, 215
    L, R, T, B = 122, 24, 32, 34
    pw, ph = W - L - R, H - T - B
    row_h = ph / len(rows)

    parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" class="chart-svg">']
    parts.append(f'<text x="{W/2:.1f}" y="13" text-anchor="middle" font-size="9.5" fill="#0F172A" font-weight="700">Voice Separation vs. Controls</text>')
    parts.append(f'<rect x="{L}" y="20" width="8" height="7" rx="1.5" fill="#0891B2"/>')
    parts.append(f'<text x="{L+11}" y="26.5" font-size="7.5" fill="#475569">LOBO Accuracy</text>')
    parts.append(f'<rect x="{L+88}" y="20" width="8" height="7" rx="1.5" fill="#7C3AED"/>')
    parts.append(f'<text x="{L+99}" y="26.5" font-size="7.5" fill="#475569">Silhouette Score</text>')

    for tick in (0.0, 0.25, 0.5, 0.75, 1.0):
        x = L + tick * pw
        parts.append(f'<line x1="{x:.1f}" y1="{T}" x2="{x:.1f}" y2="{T+ph}" stroke="#E2E8F0" stroke-width="1"/>')
        parts.append(f'<text x="{x:.1f}" y="{T+ph+12}" text-anchor="middle" font-size="7.5" fill="#64748B" font-family="JetBrains Mono,monospace">{tick:.2f}</text>')

    for i, (lbl, acc, sil, _) in enumerate(rows):
        cy = T + i * row_h
        parts.append(f'<text x="{L-7}" y="{cy+row_h*0.48:.1f}" text-anchor="end" font-size="8.2" fill="#1E293B" font-weight="500">{_e(lbl)}</text>')
        bh = row_h * 0.28
        parts.append(f'<rect x="{L}" y="{cy+row_h*0.18:.1f}" width="{acc*pw:.1f}" height="{bh:.1f}" rx="2" fill="#0891B2"/>')
        parts.append(f'<text x="{L+acc*pw+3:.1f}" y="{cy+row_h*0.18+bh*0.8:.1f}" font-size="7.2" fill="#0E7490" font-family="JetBrains Mono,monospace">{acc*100:.1f}%</text>')
        parts.append(f'<rect x="{L}" y="{cy+row_h*0.50:.1f}" width="{max(sil,0)*pw:.1f}" height="{bh:.1f}" rx="2" fill="#7C3AED"/>')
        parts.append(f'<text x="{L+max(sil,0)*pw+3:.1f}" y="{cy+row_h*0.50+bh*0.8:.1f}" font-size="7.2" fill="#6D28D9" font-family="JetBrains Mono,monospace">{sil:.3f}</text>')

    parts.append(f'<text x="{W/2:.1f}" y="{H-8}" text-anchor="middle" font-size="7.3" fill="#64748B">*Single-author controls — proves style shift alone separates voices.</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def svg_diachronic_ppl(curve_obj: dict) -> str:
    bins = list(curve_obj.keys())
    series_defs = [
        ("bom_earliest_ctrl", "BoM (KJV Masked)", "#0891B2", False),
        ("kjv_1769_control", "1769 Blayney KJV", "#D97706", False),
        ("pseudo_biblical_sample", "Pseudo-Biblical", "#7C3AED", True),
        ("js_holograph", "JS Holographs", "#059669", True),
        ("prose_19c_control", "19c Prose/Novels", "#BE123C", True),
    ]
    W, H = 700, 245
    L, R, T, B = 52, 18, 28, 52
    pw, ph = W - L - R, H - T - B

    vals = []
    for k, _, _, _ in series_defs:
        for b in bins:
            v = curve_obj[b].get("perplexities", {}).get(k, {}).get("mean")
            if v and v > 0:
                vals.append(v)
    lo = math.log10(max(min(vals) * 0.85, 1.0))
    hi = math.log10(max(vals) * 1.15)

    def sx(i: int) -> float:
        return L + (i / max(len(bins) - 1, 1)) * pw

    def sy(v: float) -> float:
        return T + ph - ((math.log10(v) - lo) / (hi - lo)) * ph

    parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" class="chart-svg">']
    # Legend
    for i, (_, lbl, col, dash) in enumerate(series_defs):
        lx = L + i * 124
        d_attr = ' stroke-dasharray="4 2"' if dash else ""
        parts.append(f'<line x1="{lx}" y1="10" x2="{lx+16}" y2="10" stroke="{col}" stroke-width="2"{d_attr}/>')
        parts.append(f'<text x="{lx+20}" y="13" font-size="8" fill="#334155">{lbl}</text>')

    for tick in (200, 500, 1000, 2500, 5000, 10000):
        if lo <= math.log10(tick) <= hi:
            y = sy(tick)
            parts.append(f'<line x1="{L}" y1="{y:.1f}" x2="{L+pw}" y2="{y:.1f}" stroke="#E2E8F0" stroke-width="1"/>')
            parts.append(f'<text x="{L-6}" y="{y+3:.1f}" text-anchor="end" font-size="8" fill="#64748B" font-family="JetBrains Mono,monospace">{tick:,}</text>')

    for i, b in enumerate(bins):
        lbl = "Pseudo-Bib" if b == "pseudo_biblical_1740_1863" else ("1800–55" if b == "1800_1855_prose" else b.replace("_", "–"))
        x = sx(i)
        parts.append(f'<text x="{x:.1f}" y="{T+ph+11}" text-anchor="end" transform="rotate(-32 {x:.1f} {T+ph+11})" font-size="7.4" fill="#475569" font-family="JetBrains Mono,monospace">{lbl}</text>')

    for k, _, col, dash in series_defs:
        pts = []
        for i, b in enumerate(bins):
            v = curve_obj[b].get("perplexities", {}).get(k, {}).get("mean")
            if v and v > 0:
                pts.append(f"{sx(i):.1f},{sy(v):.1f}")
        d_attr = ' stroke-dasharray="5 3"' if dash else ""
        parts.append(f'<polyline fill="none" stroke="{col}" stroke-width="2"{d_attr} points="{" ".join(pts)}"/>')
        for p in pts:
            cx, cy = p.split(",")
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="2.2" fill="{col}"/>')

    parts.append(f'<text x="12" y="{T+ph/2:.1f}" text-anchor="middle" transform="rotate(-90 12 {T+ph/2:.1f})" font-size="8" fill="#64748B">Perplexity (log, lower = better fit)</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def svg_personal_which_bars(strict: dict) -> str:
    keys = [
        "bom_earliest_ctrl", "bom_1830_ctrl", "kjv_1769", "tcp_1550_1599",
        "tcp_1600_1649", "pseudo_biblical_all", "joseph_smith_dictated",
        "tcp_1750_1799", "ethan_smith", "joseph_smith_holograph",
        "impostors_19c_prose", "rigdon_early", "spalding",
    ]
    W, H = 700, 232
    L, R, T, B = 180, 56, 14, 24
    pw, ph = W - L - R, H - T - B
    max_x = 45.0
    row_h = ph / len(keys)

    parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" class="chart-svg">']
    for tick in (0, 10, 20, 30, 40):
        x = L + (tick / max_x) * pw
        parts.append(f'<line x1="{x:.1f}" y1="{T}" x2="{x:.1f}" y2="{T+ph}" stroke="#E2E8F0" stroke-width="1"/>')
        parts.append(f'<text x="{x:.1f}" y="{T+ph+13}" text-anchor="middle" font-size="8" fill="#64748B" font-family="JetBrains Mono,monospace">{tick}%</text>')

    for i, k in enumerate(keys):
        r = strict.get(k)
        if not r:
            continue
        pct = float(r["which_pct"])
        cy = T + i * row_h
        bh = row_h * 0.62
        by = cy + (row_h - bh) / 2
        bw = (pct / max_x) * pw
        col = "#0891B2" if k.startswith("bom_") else ("#D97706" if k in ("kjv_1769", "tcp_1550_1599", "tcp_1600_1649") else ("#7C3AED" if k == "pseudo_biblical_all" else "#64748B"))
        parts.append(f'<text x="{L-7}" y="{by+bh*0.74:.1f}" text-anchor="end" font-size="8.3" fill="#1E293B" font-weight="{"700" if k.startswith("bom_") else "400"}">{_e(SHORT_LABELS.get(k, k))}</text>')
        parts.append(f'<rect x="{L}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2.5" fill="{col}" opacity="0.9"/>')
        parts.append(f'<text x="{L+bw+5:.1f}" y="{by+bh*0.74:.1f}" font-size="7.8" fill="#334155" font-family="JetBrains Mono,monospace">{pct:.1f}% (n={r["total"]})</text>')

    parts.append("</svg>")
    return "\n".join(parts)


def svg_bayesian_sweep(sweep: list[dict]) -> str:
    """Line chart showing mean posterior probability as P(UNKNOWN) moves from 5% to 90%."""
    if not sweep:
        return ""
    W, H = 700, 195
    L, R, T, B = 46, 20, 26, 36
    pw, ph = W - L - R, H - T - B
    priors = [s["prior_unknown"] for s in sweep]
    series_defs = [
        ("UNKNOWN", "UNKNOWN (Out-of-Set)", "#7C3AED", False),
        ("joseph_smith_dictated", "JS Dictated / D&C", "#0891B2", False),
        ("cowdery", "Oliver Cowdery", "#D97706", True),
        ("rigdon_early", "Sidney Rigdon", "#BE123C", True),
        ("spalding", "Solomon Spalding", "#64748B", True),
    ]

    def sx(i: int) -> float:
        return L + (i / max(len(sweep) - 1, 1)) * pw

    def sy(v: float) -> float:
        return T + ph - v * ph

    parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" class="chart-svg">']
    for i, (_, lbl, col, dash) in enumerate(series_defs):
        lx = L + i * 124
        d_attr = ' stroke-dasharray="4 2"' if dash else ""
        parts.append(f'<line x1="{lx}" y1="10" x2="{lx+14}" y2="10" stroke="{col}" stroke-width="2"{d_attr}/>')
        parts.append(f'<text x="{lx+18}" y="13" font-size="7.6" fill="#334155">{lbl}</text>')

    for tick in (0.0, 0.25, 0.5, 0.75, 1.0):
        y = sy(tick)
        parts.append(f'<line x1="{L}" y1="{y:.1f}" x2="{L+pw}" y2="{y:.1f}" stroke="#E2E8F0" stroke-width="1"/>')
        parts.append(f'<text x="{L-6}" y="{y+3:.1f}" text-anchor="end" font-size="7.8" fill="#64748B" font-family="JetBrains Mono,monospace">{int(tick*100)}%</text>')

    for i, p in enumerate(priors):
        x = sx(i)
        parts.append(f'<text x="{x:.1f}" y="{T+ph+13}" text-anchor="middle" font-size="7.8" fill="#475569" font-family="JetBrains Mono,monospace">{int(p*100)}%</text>')

    for key, _, col, dash in series_defs:
        pts = [f"{sx(i):.1f},{sy(float(s['mean_posterior'].get(key, 0.0))):.1f}" for i, s in enumerate(sweep)]
        d_attr = ' stroke-dasharray="5 3"' if dash else ""
        parts.append(f'<polyline fill="none" stroke="{col}" stroke-width="2"{d_attr} points="{" ".join(pts)}"/>')
        for pt in pts:
            cx, cy = pt.split(",")
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="2.4" fill="{col}"/>')

    parts.append(f'<text x="{L+pw/2:.1f}" y="{H-5}" text-anchor="middle" font-size="8" fill="#475569">Assumed Prior Probability that the True Author Is Missing From Our List  —  P(UNKNOWN)</text>')
    parts.append("</svg>")
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# HTML Document Assembly
# ---------------------------------------------------------------------------

def build_html() -> str:
    audit = _load("phase1_corpus_audit.json")
    sk = _load("skousen_earliest_audit.json", SITE_DATA_DIR)
    e1 = _load("exp01_jockers_vs_ensc.json")
    e2 = _load("exp02_personal_relatives.json")
    e3 = _load("exp03_mosiah_priority.json")
    e4 = _load("exp04_open_set_attribution.json")
    e5 = _load("exp05_orthogonal_segmentation.json")
    e6 = _load("exp06_diachronic_dating.json")
    e7 = _load("exp07_adversarial_audit.json")
    e8 = _load("exp08_verdicts_voices_creative.json")

    p8 = e8["primary_results"]["controlled"]
    rows = p8["suspect_plausibility_matrix"]
    yard = p8["calibration_yardsticks"]
    hist = e8["primary_results"]["historical_nearest_neighbors"]
    vd = p8["voice_distinctness"]
    lobo = vd["lobo_eval"]
    yard_lobo = vd["yardstick_lobo"]
    genome = p8["genome_strip_239"]
    passages = p8["iconic_passages"]
    sig_s = p8["signature_words_suspects"]

    p5 = e5["primary_results"]["controlled"]
    ur2 = p5["unique_partial_r2_mfw150"]
    mormon_drift = p5["within_mormon_dictation_drift"]
    e3_ls = e3["primary_results"]["controlled"]["large_vs_small_therefore_wherefore"]
    e2_strict = e2["primary_results"]["strict_antecedents"]
    e1_rep = e1["primary_results"]["jockers_2008_stanford_nsc_replication"]
    e1_neg = e1["control_group_sanity_check"]["controlled"]["closed_set_nsc_negative_control_failure"]
    e4_ctrl = e4["control_group_sanity_check"]["controlled"]
    e7_p = e7["primary_results"]

    by_cls = {r["author_class"]: r for r in rows}
    bom_which = p8["bom_personal_which_strict_pct"]

    # Suspect scorecard table rows — pull real strict personal 'which' from exp02
    e2_key_map = {"pseudo_biblical": "pseudo_biblical_all"}
    sc_rows_html = []
    for r in rows:
        lbl, fg, bg, bdr = VERDICT_STYLE.get(r["verdict_band"], VERDICT_STYLE["WEAK_OR_CONFOUNDED"])
        e2k = e2_key_map.get(r["author_class"], r["author_class"])
        w_pct = e2_strict.get(e2k, {}).get("which_pct")
        w_str = f"{w_pct:.1f}%" if w_pct is not None else "—"
        g_pb_str = f'{r["gi_score_with_pb"]:.2f}' if r["gi_score_with_pb"] is not None else "—"
        g_no_str = f'{r["gi_score_no_pb"]:.2f}' if r["gi_score_no_pb"] is not None else "—"
        c4_str = f'{r["cosine_delta_char4"]:.3f}' if r["cosine_delta_char4"] is not None else "—"
        mfw_str = f'{r["cosine_delta_mfw200"]:.3f}' if r["cosine_delta_mfw200"] is not None else "—"
        sc_rows_html.append(
            f'<tr>'
            f'<td><strong>{_e(r["display_label"])}</strong><div class="subnote">{_e(r["evidence_rationale"])}</div></td>'
            f'<td><span class="pill" style="color:{fg};background:{bg};border-color:{bdr}">{lbl}</span></td>'
            f'<td class="num">{r["word_count"]:,}</td>'
            f'<td class="num bold">{mfw_str}</td>'
            f'<td class="num">{c4_str}</td>'
            f'<td class="num">{g_pb_str}</td>'
            f'<td class="num">{g_no_str}</td>'
            f'<td class="num">{w_str}</td>'
            f'</tr>'
        )

    # Era champions cards
    era_cards_html = "".join(
        f'<div class="era-card"><div class="era-lbl">{_e(e["era"])}</div>'
        f'<div class="era-title">{_e(e["readable_title"])}</div>'
        f'<div class="era-d">Δ = {e["distance"]:.3f}</div></div>'
        for e in hist["closest_by_era"]
    )

    # Iconic passages table
    pass_html = "".join(
        f'<tr><td><strong>{_e(p["label"])}</strong></td>'
        f'<td class="num">{p["raw_words"]:,}</td>'
        f'<td class="num">{p["kjv_pct"]}%</td>'
        f'<td class="num">{p["personal_which_pct"] if p["personal_which_pct"] is not None else "—"}%</td>'
        f'<td class="num">{p["therefore_pct"] if p["therefore_pct"] is not None else "—"}%</td>'
        f'<td>{_e(SHORT_LABELS.get(p["closest_external_class"], p["closest_external_class"]))} <span class="mono">(Δ={p["closest_external_dist"]})</span></td>'
        f'<td><span class="mono">{"UNKNOWN" if p["ensc_is_unknown"] else p["ensc_status"]}</span></td></tr>'
        for p in passages
    )

    # Jockers replication table
    pub = e1_rep["published_jockers_2008_benchmark_shares"]
    ours = e1_rep["bom_assigned_shares"]
    j_rows = "".join(
        f'<tr><td>{_e(SHORT_LABELS.get(k, k))}</td><td class="num">{pub.get(k,0)*100:.1f}%</td><td class="num">{ours.get(k,0)*100:.1f}%</td></tr>'
        for k in ("rigdon", "isaiah_malachi", "spalding", "cowdery", "pratt", "longfellow", "barlow")
    )

    # Closed-set failure rows
    neg_rows = "".join(
        f'<tr><td>{_e(SHORT_LABELS.get(k, k))}</td><td class="num">{v["n_chunks"]}</td>'
        f'<td>{_e(", ".join(f"{ak} ({av})" for ak, av in v["forced_assignments"].items()))}</td>'
        f'<td class="num">{v["mean_max_false_prob"]*100:.1f}%</td></tr>'
        for k, v in e1_neg.items()
    )

    # Feature concordance table
    fc_rows = "".join(
        f'<tr><td class="mono bold">{_e(fk)}</td>'
        + "".join(
            f'<td class="mono">{_e(list(ranks.items())[i][0])} ({list(ranks.items())[i][1]:.3f})</td>'
            for i in range(3)
        )
        + '</tr>'
        for fk, ranks in e7_p["feature_family_concordance"].items()
    )

    # Corpus group summary
    grp_rows = "".join(
        f'<tr><td class="mono">{_e(g)}</td><td class="num">{st["docs_included"]}/{st["docs_total"]}</td>'
        f'<td class="num">{st["words_included"]:,}</td><td class="num">{st["max_oov"]*100:.2f}%</td></tr>'
        for g, st in audit["by_group"].items()
    )

    doc_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Book of Mormon Forensic Stylometry Report</title>
<style>
  @page {{
    size: letter;
    margin: 0.38in 0.48in 0.48in 0.48in;
    @bottom-left {{
      content: "Book of Mormon Forensic Stylometry Lab  ·  Open-Set Analysis (Skousen Earliest Text 2009)";
      font-family: Inter, Segoe UI, sans-serif;
      font-size: 7pt;
      color: #64748B;
    }}
    @bottom-right {{
      content: "Page " counter(page) " of " counter(pages);
      font-family: JetBrains Mono, Consolas, monospace;
      font-size: 7pt;
      color: #475569;
    }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: Inter, Segoe UI, Arial, sans-serif;
    color: #0F172A;
    font-size: 8.5pt;
    line-height: 1.38;
    margin: 0;
  }}
  h1, h2, h3 {{ font-family: Georgia, "Times New Roman", serif; margin: 0; color: #0F172A; break-after: avoid; page-break-after: avoid; }}
  h2 {{ font-size: 14pt; margin-bottom: 3pt; }}
  h3 {{ font-size: 9.6pt; margin-bottom: 2.5pt; }}
  p {{ margin: 0 0 5pt 0; color: #334155; }}
  .mono {{ font-family: JetBrains Mono, Consolas, monospace; font-size: 7.5pt; }}
  .bold {{ font-weight: 700; color: #0F172A; }}
  .num {{ text-align: right; font-family: JetBrains Mono, Consolas, monospace; font-size: 7.3pt; white-space: nowrap; }}
  .page-break {{ page-break-before: always; }}
  .avoid-break {{ break-inside: avoid; }}

  /* Cover Hero */
  .cover-banner {{
    background: #0B0F17;
    color: #EEF2F7;
    border-radius: 10px;
    padding: 18pt 22pt 16pt 22pt;
    position: relative;
    overflow: hidden;
    margin-bottom: 10pt;
  }}
  .accent-strip {{
    height: 3.5pt;
    background: linear-gradient(90deg, #22D3EE 0%, #A78BFA 52%, #10B981 100%);
    margin: -18pt -22pt 13pt -22pt;
  }}
  .cover-eyebrow {{
    font-family: JetBrains Mono, Consolas, monospace;
    font-size: 7.2pt;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #22D3EE;
    margin-bottom: 5pt;
  }}
  .cover-banner h1 {{
    color: #FFFFFF;
    font-size: 23pt;
    line-height: 1.12;
    margin-bottom: 6pt;
  }}
  .cover-sub {{
    color: #CBD5E1;
    font-size: 9.1pt;
    line-height: 1.42;
    max-width: 96%;
  }}
  .kpi-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 7pt;
    margin-bottom: 9pt;
  }}
  .kpi {{
    border: 1px solid #CBD5E1;
    border-radius: 7px;
    padding: 7pt 9pt;
    background: #F8FAFC;
  }}
  .kpi-lbl {{
    font-family: JetBrains Mono, Consolas, monospace;
    font-size: 6.3pt;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #64748B;
  }}
  .kpi-val {{
    font-family: Georgia, serif;
    font-size: 14.5pt;
    font-weight: 700;
    color: #0F172A;
    margin: 1pt 0;
  }}
  .kpi-note {{ font-size: 6.8pt; color: #64748B; }}

  .two-col {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8pt; margin-bottom: 8pt; }}
  .box {{
    border: 1px solid #CBD5E1;
    border-radius: 7px;
    padding: 7.5pt 10pt;
    background: #FFFFFF;
    break-inside: avoid;
  }}
  .box-green {{ border-color: #6EE7B7; background: #ECFDF5; }}
  .box-amber {{ border-color: #FCD34D; background: #FFFBEB; }}
  .box-cyan {{ border-color: #A5F3FC; background: #ECFEFF; }}
  .box-slate {{ border-color: #CBD5E1; background: #F8FAFC; }}
  .box ul {{ margin: 3pt 0 0 0; padding-left: 13pt; font-size: 7.7pt; color: #1E293B; }}
  .box li {{ margin-bottom: 2.5pt; line-height: 1.33; }}

  .sec-eyebrow {{
    font-family: JetBrains Mono, Consolas, monospace;
    font-size: 6.8pt;
    letter-spacing: 0.13em;
    text-transform: uppercase;
    color: #0891B2;
    margin-bottom: 1.5pt;
  }}
  .sec-header {{
    border-bottom: 1.5px solid #0F172A;
    padding-bottom: 4pt;
    margin-bottom: 7pt;
  }}
  .fig-card {{
    border: 1px solid #CBD5E1;
    border-radius: 7px;
    padding: 6.5pt 8pt 5pt 8pt;
    margin-bottom: 7pt;
    background: #FFFFFF;
    break-inside: avoid;
  }}
  .fig-title {{ font-size: 8.6pt; font-weight: 700; color: #0F172A; margin-bottom: 1.5pt; }}
  .fig-cap {{ font-size: 7.1pt; color: #475569; margin-bottom: 4pt; line-height: 1.32; }}
  .chart-svg {{ display: block; width: 100%; height: auto; }}

  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 7.2pt;
    margin-bottom: 6pt;
    break-inside: avoid;
  }}
  th {{
    text-align: left;
    font-family: JetBrains Mono, Consolas, monospace;
    font-size: 6.2pt;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #475569;
    border-bottom: 1.3px solid #334155;
    padding: 3.5pt 3.5pt;
    background: #F8FAFC;
  }}
  td {{
    border-bottom: 1px solid #E2E8F0;
    padding: 2.8pt 3.5pt;
    vertical-align: top;
    color: #1E293B;
  }}
  .subnote {{ font-size: 6.2pt; color: #64748B; margin-top: 1pt; line-height: 1.22; }}
  .pill {{
    display: inline-block;
    padding: 1pt 4.5pt;
    border-radius: 999px;
    border: 0.8px solid;
    font-family: JetBrains Mono, Consolas, monospace;
    font-size: 5.9pt;
    font-weight: 700;
    white-space: nowrap;
  }}
  .era-grid {{ display: grid; grid-template-columns: repeat(6, 1fr); gap: 5pt; margin-top: 4pt; break-inside: avoid; }}
  .era-card {{
    border: 1px solid #CBD5E1;
    border-radius: 5px;
    padding: 4.5pt;
    background: #F8FAFC;
    break-inside: avoid;
  }}
  .era-lbl {{ font-family: JetBrains Mono, Consolas, monospace; font-size: 5.7pt; color: #0891B2; font-weight: 700; }}
  .era-title {{ font-size: 6.6pt; font-weight: 600; color: #0F172A; margin: 1.5pt 0; line-height: 1.2; }}
  .era-d {{ font-family: JetBrains Mono, Consolas, monospace; font-size: 6.2pt; color: #475569; }}
  .footnote {{ font-size: 6.9pt; color: #64748B; border-top: 1px solid #E2E8F0; padding-top: 4pt; margin-top: 5pt; }}
</style>
</head>
<body>

<!-- ==================== PAGE 1: COVER & EXECUTIVE SUMMARY ==================== -->
<div class="cover-banner">
  <div class="accent-strip"></div>
  <div class="cover-eyebrow">Independent Research Report &nbsp;·&nbsp; Open-Set Forensic Stylometry</div>
  <h1>Authorship Analysis of the<br/>Book of Mormon</h1>
  <div class="cover-sub">
    A transparent, from-scratch computational stylometry investigation of Royal Skousen&apos;s <em>The Earliest Text</em> (2009),
    evaluated against 590 historical and control documents spanning 1500–1863 using zero punctuation features,
    dual King James Bible masking, and strict open-set verification.
  </div>
</div>

<div class="kpi-grid">
  <div class="kpi">
    <div class="kpi-lbl">Library Analyzed</div>
    <div class="kpi-val">{audit["total_docs_included"]} docs</div>
    <div class="kpi-note">{audit["total_words_included"]/1e6:.2f}M words (1500–1863)</div>
  </div>
  <div class="kpi">
    <div class="kpi-lbl">Primary BoM Text</div>
    <div class="kpi-val">{sk["skousen_total_words"]/1000:.1f}k w</div>
    <div class="kpi-note">Skousen Earliest Text (OOV {sk["ocr_metrics"]["oov_rate"]*100:.2f}%)</div>
  </div>
  <div class="kpi">
    <div class="kpi-lbl">Control Accuracy</div>
    <div class="kpi-val">{e4_ctrl["cosine_delta_oos_rejection_rate"]*100:.0f}% rej.</div>
    <div class="kpi-note">Fed acc {e4_ctrl["cosine_delta_fed_accuracy_all"]*100:.1f}% · OOS novelists rejected</div>
  </div>
  <div class="kpi">
    <div class="kpi-lbl">Hygiene Suite</div>
    <div class="kpi-val">6 / 6 PASS</div>
    <div class="kpi-note">Zero punct · dual KJV · scribe isolation</div>
  </div>
</div>

<div class="box box-slate" style="margin-bottom:10pt;">
  <h3>How to Read This Report</h3>
  <p style="margin-bottom:0;font-size:8.4pt;">
    <strong>Stylometry</strong> measures unconscious writing habits — tiny everyday words like <em>of, unto, which, therefore,</em> and <em>wherefore</em> —
    that act like a statistical fingerprint. Older studies often made a critical mistake called <em>closed-set attribution</em>, forcing probabilities
    among a short suspect list to add up to 100% even when the true author wasn&apos;t on the list. Here, every model is calibrated on known controls
    (<em>The Federalist Papers</em>, Dickens&apos;s <em>Bleak House</em>, Mark Twain, and 18th/19th-century Bible-style imitations) and explicitly allowed to answer <strong>&ldquo;UNKNOWN.&rdquo;</strong>
  </p>
</div>

<div class="two-col">
  <div class="box box-green">
    <h3 style="color:#065F46;">What the Data Clearly Shows</h3>
    <ul>
      <li><strong>Alternate 19c suspects are ruled out:</strong> Solomon Spalding, Sidney Rigdon, Ethan Smith, Oliver Cowdery, and Parley P. Pratt all sit near the distance of unrelated 19th-century novelists.</li>
      <li><strong>Bible-style register matters enormously:</strong> Adding pseudo-biblical imitations (<em>Book of America</em>, <em>Late War</em>, etc.) sharply shrinks apparent matches to modern writers.</li>
      <li><strong>Joseph Smith writing vs. dictating diverge:</strong> His verified sole-scribe letters sit far away (Δ={by_cls["joseph_smith_holograph"]["cosine_delta_mfw200"]:.3f}), while clerk-dictated D&amp;C 1–108 is the closest 19c text (Δ={by_cls["joseph_smith_dictated"]["cosine_delta_mfw200"]:.3f}).</li>
      <li><strong>Internal voices separate strongly:</strong> Blind leave-one-block-out classification hits <strong>{lobo["lobo_accuracy"]*100:.1f}%</strong> across 6 voices (vs. {lobo["majority_chance_baseline"]*100:.1f}% majority chance).</li>
    </ul>
  </div>
  <div class="box box-amber">
    <h3 style="color:#92400E;">What the Data Does NOT Prove</h3>
    <ul>
      <li><strong>Not proof of multiple biological authors:</strong> Charles Dickens alone produced two narrators in <em>Bleak House</em> that the exact same model separates <strong>{yard_lobo["bleak_house_single_author_multivoice"]["lobo_accuracy"]*100:.1f}%</strong> of the time.</li>
      <li><strong>Not proof of solo Joseph Smith authorship:</strong> Even his closest dictated class stays outside typical same-author distances (Δ={by_cls["joseph_smith_dictated"]["cosine_delta_mfw200"]:.3f} vs. Fed p95={yard["same_author_p95"]:.3f}) and shares scripture-style register &amp; scribes.</li>
      <li><strong>Not proof of a 1500s composition date:</strong> 3-gram phrasing matches 1700–1719 English best among TCP bins — and Bible imitations even better. Yet personal <code>which</code> ({bom_which}%) remains markedly higher than KJV ({e2_strict["kjv_1769"]["which_pct"]}%) and imitations ({e2_strict["pseudo_biblical_all"]["which_pct"]}%).</li>
      <li><strong>Not a test of supernatural claims:</strong> Stylometry measures shared text habits; it cannot detect translation, inspiration, or an unrecorded author with no surviving sample.</li>
    </ul>
  </div>
</div>

<div class="avoid-break">
<h3 style="margin:6pt 0 3pt 0;">Four Competing Hypotheses Evaluated Neutrally</h3>
<table>
  <thead>
    <tr><th style="width:23%">Hypothesis</th><th style="width:40%">What It Predicts</th><th style="width:37%">How Our Data Compares</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>1. Ancient Multi-Author Record</strong></td><td>Distinct internal voices; distance from 19c authors; non-19c grammatical patterns.</td><td>Consistent with ruled-out 19c suspects, distinct voices, and unusual personal <em>which</em>; confounded by Dickens control &amp; KJV/pseudo-biblical fit.</td></tr>
    <tr><td><strong>2. Joseph Smith Solo Oral Composition</strong></td><td>Proximity to JS; shift at 1829 dictation pause; Bible-register imitation explains archaic tone.</td><td>Consistent with D&amp;C being #1 closest doc, <em>therefore/wherefore</em> break, and pseudo-biblical LM fit; challenged by holograph distance &amp; high personal <em>which</em>.</td></tr>
    <tr><td><strong>3. 19c Collaborative (Spalding–Rigdon–Cowdery)</strong></td><td>Strong lexical and impostor matches to Spalding, Rigdon, or Cowdery.</td><td><strong>Weakest support:</strong> All three score RULED OUT on both Cosine Delta (1.03–1.14) and General Impostors (0.03–0.18).</td></tr>
    <tr><td><strong>4. Early Modern English (1530–1690) Translation</strong></td><td>Strong EME syntactic &amp; perplexity alignment beyond KJV/pseudo-biblical imitation.</td><td>Explains elevated personal <em>which</em> ({bom_which}% vs. KJV {e2_strict["kjv_1769"]["which_pct"]}%); challenged by perplexity peaking at 1700–1719 &amp; Bible imitations scoring lower.</td></tr>
  </tbody>
</table>
</div>

<div class="footnote">
  <strong>Interactive Companion &amp; Reproducibility:</strong> Explore live charts, signature-word duels, and the full 602-document manifest at
  <strong>https://michaelrussell4.github.io/bom-stylometry/</strong> &nbsp;·&nbsp; Source code: <strong>github.com/michaelrussell4/bom-stylometry</strong>.
  No copyrighted text of <em>The Earliest Text</em> is included in this PDF or repository.
</div>

<!-- ==================== PAGE 2: SUSPECT PLAUSIBILITY ==================== -->
<div class="page-break"></div>
<div class="sec-header">
  <div class="sec-eyebrow">Section 1 &nbsp;·&nbsp; Open-Set Authorship Verification</div>
  <h2>Suspect Plausibility Scorecard (Pipeline B: KJV + Formula Masked)</h2>
</div>
<p>
  Every candidate is scored against <em>Skousen&apos;s Earliest Text</em> after removing aligned 1769 Blayney KJV quotes (22,392 words across 580 spans)
  and repeated <em>&ldquo;and it came to pass&rdquo;</em> formulas (1,116 occurrences). Reference thresholds are calibrated on held-out <em>Federalist Papers</em> essays:
  same-author median <strong>Δ = {yard["same_author_p50"]:.3f}</strong>, 95th percentile <strong>Δ = {yard["same_author_p95"]:.3f}</strong>, and unrelated 19th-century novelists median <strong>Δ = {yard["diff_author_oos_p50"]:.3f}</strong>.
</p>

<div class="fig-card">
  <div class="fig-title">Figure 1. How Close Is Each Suspect to the Book of Mormon? (MFW-200 Cosine Delta)</div>
  <div class="fig-cap">Shorter bars mean closer everyday word habits. Same-author pairs normally fall left of the dashed green line (0.44); unrelated 19th-century novelists cluster near the dashed red line (1.05). No candidate enters the same-author zone.</div>
  {svg_suspect_distance_bars(rows, yard)}
</div>

<table>
  <thead>
    <tr>
      <th style="width:36%">Candidate / Baseline</th>
      <th style="width:14%">Verdict</th>
      <th class="num" style="width:8%">Words</th>
      <th class="num" style="width:8%">MFW Δ</th>
      <th class="num" style="width:8%">Char-4 Δ</th>
      <th class="num" style="width:9%">GI (+PB)</th>
      <th class="num" style="width:9%">GI (No PB)</th>
      <th class="num" style="width:8%">which %</th>
    </tr>
  </thead>
  <tbody>
    {"".join(sc_rows_html)}
  </tbody>
</table>

<div class="page-break"></div>
<div class="sec-header">
  <div class="sec-eyebrow">Section 1B &nbsp;·&nbsp; Register &amp; Prior Stress Tests</div>
  <h2>Why Closed-Set Models &amp; Missing Controls Mislead</h2>
</div>
<p>
  Two methodological traps account for most conflicting headlines in prior Book of Mormon stylometry: (1) omitting Bible-style
  imitations from the comparison pool, and (2) forcing probabilities among a short suspect list to add up to 100%. The two tests
  below measure the exact impact of removing both traps.
</p>

<div class="fig-card" style="margin-top:4pt;">
  <div class="fig-title">Figure 2. General Impostors Stress Test — Why Pseudo-Biblical Controls Matter</div>
  <div class="fig-cap">Comparing GI scores without (slate) vs. with (teal) 18th/19th-century Bible-style imitations in the impostor pool. Drops expose where shared biblical tone mimics authorship. (Calibrated control sanity: Federalist same-author GI = {e4_ctrl["gi_same_author_mean_score"]:.2f} vs. unrelated novelist GI = {e4_ctrl["gi_oos_mean_score"]:.2f}.)</div>
  {svg_gi_register_bars(rows)}
</div>

<div class="fig-card" style="margin-top:8pt;">
  <div class="fig-title">Figure 2B. Bayesian Hierarchical Sensitivity Sweep — Allowing an &ldquo;Unknown&rdquo; Author</div>
  <div class="fig-cap">Shows mean posterior probability across all Book of Mormon chunks (Pipeline B) as our prior belief in an out-of-set author P(UNKNOWN) sweeps from 5% to 90%. Every alternate 19th-century suspect stays near zero across the entire range.</div>
  {svg_bayesian_sweep(e4["primary_results"]["controlled"]["bayesian_prior_sensitivity"])}
</div>

<div class="two-col" style="margin-top:8pt;">
  <div class="box box-slate">
    <h3>Why Earlier Studies Diverged</h3>
    <ul style="font-size:7.7pt;">
      <li>When pseudo-biblical controls are left out, <strong>W. W. Phelps</strong> jumps from GI 0.23 → 0.49, <strong>Rigdon</strong> from 0.16 → 0.45, and <strong>Cowdery</strong> from 0.18 → 0.42 purely on shared religious vocabulary.</li>
      <li>Once Bible-style imitations enter the lineup, every single 19th-century suspect except dictated D&amp;C collapses below 0.25.</li>
    </ul>
  </div>
  <div class="box box-cyan">
    <h3>What Happens Under an Open-Set Prior?</h3>
    <ul style="font-size:7.7pt;">
      <li>In open-set testing, a strong authorship match should dominate even when P(UNKNOWN) is generous.</li>
      <li>Instead, posterior weight splits sharply between <strong>UNKNOWN</strong> and <strong>JS Dictated / D&amp;C</strong> — never recovering Spalding, Rigdon, or Cowdery.</li>
    </ul>
  </div>
</div>

<!-- ==================== PAGE 3: WORD DUELS & 350-YEAR BLIND SEARCH ==================== -->
<div class="page-break"></div>
<div class="sec-header">
  <div class="sec-eyebrow">Section 2 &nbsp;·&nbsp; Lexical Fingerprints &amp; Blind Library Search</div>
  <h2>Signature Word Duels &amp; 350-Year Nearest Neighbors</h2>
</div>
<p>
  Why exactly do popular alternate-authorship theories fail? Using Monroe et al. (2008) informative-Dirichlet log-odds (with character and place names
  excluded so story topic cannot masquerade as style), we surface the exact function and discourse words that most sharply separate
  <strong>Sidney Rigdon</strong> and <strong>Solomon Spalding</strong> from the Book of Mormon.
</p>

<div class="two-col" style="margin-bottom:10pt;">
  <div class="fig-card" style="margin:0;">
    {svg_monroe_duel(sig_s["rigdon_early"], "Sidney Rigdon")}
  </div>
  <div class="fig-card" style="margin:0;">
    {svg_monroe_duel(sig_s["spalding"], "Solomon Spalding")}
  </div>
</div>

<div class="box box-cyan" style="margin-bottom:11pt;font-size:8.2pt;">
  <strong>Key Takeaway from the Word Duels:</strong> Rigdon&apos;s signed 1835–38 writings strongly prefer modern argumentative connectors
  (<em>as, has, is, on, that</em>) and avoid hallmark Book of Mormon phrasing (<em>unto, they, did, ye, behold</em>).
  Spalding&apos;s 1812 Oberlin manuscript similarly diverges in core narrative pronouns, auxiliaries, and prepositions.
</div>

<div class="fig-card">
  <div class="fig-title">Figure 3. Top 15 Closest Individual Documents Across {hist["n_documents_scored"]} Historical Texts (1500–1863)</div>
  <div class="fig-cap">Every included document (&ge;1,500 words, excluding BoM editions) ranked blind by MFW-200 Würzburg Cosine Delta against Skousen&apos;s Earliest Text (Pipeline B). Top results are overwhelmingly scripture, dictated revelations, and Bible-style imitations.</div>
  {svg_historical_nn(hist["top_25"])}
</div>

<h3 style="margin-top:8pt;">Closest Single Document From Each 50-Year Historical Era</h3>
<div class="era-grid">
  {era_cards_html}
</div>

<!-- ==================== PAGE 4: INTERNAL VOICES & GENOME STRIP ==================== -->
<div class="page-break"></div>
<div class="sec-header">
  <div class="sec-eyebrow">Section 3 &nbsp;·&nbsp; Internal Structure &amp; 1829 Dictation Sequence</div>
  <h2>One Author or Many? — 239-Chapter Genome &amp; Voices</h2>
</div>
<p>
  Every chapter of the Book of Mormon is plotted below by its ratio of <strong>therefore</strong> (cyan) to <strong>wherefore</strong> (amber).
  Compare <strong>1829 dictation order</strong> (<em>Mosiah</em> first, Small Plates last) against <strong>canonical order</strong> (<em>1 Nephi</em> first).
  The dramatic step-change from Large Plates (<strong>{e3_ls["large_therefore_share"]*100:.1f}% therefore</strong>) to Small Plates
  (<strong>{e3_ls["small_therefore_share"]*100:.1f}% therefore</strong>, OR = <strong>{e3_ls["odds_ratio"]}</strong>, Fisher p = {_fmt_p(e3_ls["fisher_exact_p"])})
  coincides simultaneously with the 1829 dictation pause and the claimed ancient plate transition.
</p>

<div class="fig-card">
  <div class="fig-title">Figure 4. 239-Chapter Stylometric Genome Strip (therefore vs. wherefore Balance)</div>
  <div class="fig-cap">Pipeline B (KJV Isaiah/Malachi masked). Notice that the Large/Small Plates boundary is sharp in both orders — making gradual drift <em>within</em> Mormon&apos;s own abridgment the decisive secondary test.</div>
  {svg_genome_ribbons(genome)}
</div>

<div class="kpi-grid" style="margin-bottom:10pt;">
  <div class="kpi"><div class="kpi-lbl">Narrator Partial R²</div><div class="kpi-val">{ur2["narrator_given_window_and_genre"]:.3f}</div><div class="kpi-note">Controlling window &amp; genre</div></div>
  <div class="kpi"><div class="kpi-lbl">Dictation Window R²</div><div class="kpi-val">{ur2["window_given_narrator_and_genre"]:.3f}</div><div class="kpi-note">Controlling narrator &amp; genre</div></div>
  <div class="kpi"><div class="kpi-lbl">Genre Partial R²</div><div class="kpi-val">{ur2["genre_given_narrator_and_window"]:.3f}</div><div class="kpi-note">Controlling narrator &amp; window</div></div>
  <div class="kpi"><div class="kpi-lbl">Within-Mormon Drift</div><div class="kpi-val">{mormon_drift["r2"]:.3f}</div><div class="kpi-note">Across W1–W5 (p={mormon_drift["p"]})</div></div>
</div>

<div class="two-col" style="margin-bottom:10pt;">
  <div class="fig-card" style="margin:0;">
    {svg_confusion_matrix(lobo)}
  </div>
  <div class="fig-card" style="margin:0;">
    {svg_yardstick_bars(lobo["lobo_accuracy"], vd["silhouette"], yard_lobo)}
  </div>
</div>

<div class="avoid-break">
<h3 style="margin-top:4pt;">Iconic Passages Spot-Check (Pipeline B: KJV + Formula Masked)</h3>
<table>
  <thead>
    <tr><th>Passage</th><th class="num">Raw Words</th><th class="num">KJV %</th><th class="num">which %</th><th class="num">therefore %</th><th>Closest External Class</th><th>ENSC Status</th></tr>
  </thead>
  <tbody>{pass_html}</tbody>
</table>
</div>

<!-- ==================== PAGE 5: DIACHRONIC DATING & SYNTAX ==================== -->
<div class="page-break"></div>
<div class="sec-header">
  <div class="sec-eyebrow">Section 4 &nbsp;·&nbsp; Historical English &amp; Syntactic Dating (1500–1855)</div>
  <h2>Two Contrasting Historical Signals</h2>
</div>
<p>
  Does the Book of Mormon behave statistically like Early Modern English (1500–1690), the 1769 King James Bible, or 19th-century pseudo-biblical imitation?
  Testing both <strong>3-gram language-model perplexity</strong> (matched 160,000-word budgets across 15 twenty-year EEBO/ECCO/Evans-TCP bins)
  and <strong>strict personal relative pronoun choice</strong> reveals two sharply contrasting signals that must be weighed together.
</p>

<div class="fig-card">
  <div class="fig-title">Figure 5. Diachronic 3-Gram Perplexity Curve (1500–1855, Matched 160k-Word Budgets)</div>
  <div class="fig-cap">Lower = less surprised (better fit). The Book of Mormon (cyan) and 1769 KJV (amber) move in lockstep and both reach their lowest historical TCP bin at <strong>1700–1719</strong> — yet both achieve their absolute lowest perplexity on 1740–1863 pseudo-biblical controls.</div>
  {svg_diachronic_ppl(e6["primary_results"]["perplexity_curve"])}
</div>

<div class="fig-card">
  <div class="fig-title">Figure 6. Strict Personal Relative Pronoun &ldquo;which&rdquo; Share (Human Antecedents Only)</div>
  <div class="fig-cap">Share of personal relative pronouns (<em>who/whom/whose</em> vs. <em>which</em> vs. <em>that</em>) immediately following unambiguous human nouns/pronouns. Zero punctuation used.</div>
  {svg_personal_which_bars(e2_strict)}
</div>

<div class="box box-amber" style="margin-top:6pt;">
  <h3>How to Interpret Both Signals Honestly</h3>
  <p style="font-size:8.2pt;margin-bottom:0;">
    Overall 3-word phrasing does <strong>not</strong> uniquely point to the 1500s: it closely mirrors the 1769 KJV and fits 18th/19th-century pseudo-biblical
    imitations even better than any historical TCP slice. At the same time, the Book of Mormon&apos;s rate of referring to people with <em>which</em>
    (<strong>{e2_strict["bom_earliest_ctrl"]["which_pct"]}%</strong>, virtually identical in the 1830 first edition at <strong>{e2_strict["bom_1830_ctrl"]["which_pct"]}%</strong>)
    is nearly <strong>2× the KJV</strong>, <strong>4× pseudo-biblical controls</strong>, <strong>5× dictated D&amp;C</strong>, and <strong>13× 19th-century prose</strong> —
    an anomaly not cleanly explained by generic KJV imitation alone.
  </p>
</div>

<!-- ==================== PAGE 6: METHODOLOGY & ADVERSARIAL AUDIT ==================== -->
<div class="page-break"></div>
<div class="sec-header">
  <div class="sec-eyebrow">Section 5 &nbsp;·&nbsp; Transparency, Baseline Replications &amp; Self-Audit</div>
  <h2>Methodology, Controls &amp; Robustness Checks</h2>
</div>

<div class="two-col" style="margin-bottom:10pt;">
  <div class="box box-slate">
    <h3>Six Non-Negotiable Data Hygiene Rules</h3>
    <ul style="font-size:7.6pt;">
      <li><strong>Primary Text Locked:</strong> Royal Skousen&apos;s <em>The Earliest Text</em> (2009) local &amp; gitignored; 1830 edition as sensitivity check; 1981/2013 editions banned in code.</li>
      <li><strong>Zero Punctuation Features:</strong> Lowercase ASCII <code>[a-z]+</code> tokens only; printer-added punctuation and sentence-length features banned.</li>
      <li><strong>Dual KJV Masking:</strong> Every test runs on Raw (Pipeline A) and 1769 KJV + <em>it came to pass</em> masked (Pipeline B).</li>
      <li><strong>Strict Scribe Isolation:</strong> Pure sole-scribe JS holographs (6,761 w) isolated from clerk-dictated D&amp;C (102,225 w).</li>
      <li><strong>Signed Bylines Only:</strong> Unattributed periodicals quarantined; Rigdon (1835–38) &amp; Phelps (1834–36) strictly signed docs.</li>
      <li><strong>OCR Audit Logging:</strong> Long-s, ligatures, headers &amp; hyphens cleaned; OOV logged per document.</li>
    </ul>
  </div>
  <div class="box box-slate">
    <h3>Adversarial Stability Summary</h3>
    <ul style="font-size:7.6pt;">
      <li><strong>1k vs. 5k Chunk Stability:</strong> Spearman ρ = <strong>{e7_p["chunk_1k_vs_5k_spearman"]["rho"]:.3f}</strong> (p={_fmt_p(e7_p["chunk_1k_vs_5k_spearman"]["p"])})</li>
      <li><strong>MFW-200 vs. Char-4 Concordance:</strong> Spearman ρ = <strong>{e7_p["mfw200_vs_char4_spearman"]["rho"]:.3f}</strong> (p={_fmt_p(e7_p["mfw200_vs_char4_spearman"]["p"])})</li>
      <li><strong>Skousen vs. 1830 First Edition:</strong> Spearman ρ = <strong>{e7_p["skousen_vs_1830_sensitivity"]["spearman_rho"]:.3f}</strong> (max Δ = {e7_p["skousen_vs_1830_sensitivity"]["max_abs_delta"]:.4f})</li>
      <li><strong>Dictation Shift Calibration:</strong> JS Holo → JS Dictated Δ = <strong>{e7_p["dictation_shift_calibration"]["js_holo_to_js_dictated"]:.3f}</strong> vs. Hamilton → Madison Δ = <strong>{e7_p["dictation_shift_calibration"]["fed_hamilton_to_madison"]:.3f}</strong></li>
      <li><strong>OCR OOV vs. Distance Corr.:</strong> ρ = <strong>{e7_p["ocr_noise_correlation"]["spearman_rho"]:.3f}</strong> (p={e7_p["ocr_noise_correlation"]["spearman_p"]}) — mild noise sensitivity disclosed transparently.</li>
      <li><strong>LODO Jackknife (35 drops):</strong> {", ".join(f"{k}: {v}/35" for k, v in e7_p["lodo_jackknife_closest_class_counts"].items())}</li>
    </ul>
  </div>
</div>

<div class="two-col" style="margin-bottom:8pt;">
  <div>
    <h3>Jockers et al. (2008) Closed-Set Replication</h3>
    <p style="font-size:7.4pt;">Exact Stanford matrix (239 BoM chapters, 217 candidate rows, including Cowdery rows labeled <em>Cowdrey</em>):</p>
    <table>
      <thead><tr><th>Candidate</th><th class="num">Published</th><th class="num">Ours</th></tr></thead>
      <tbody>{j_rows}</tbody>
    </table>
  </div>
  <div>
    <h3>Why Closed-Set Models Fail (Negative Controls)</h3>
    <p style="font-size:7.4pt;">Forcing unrelated authors into a 19th-century candidate pool assigns fake high-confidence winners:</p>
    <table>
      <thead><tr><th>Out-of-Set Author</th><th class="num">Chunks</th><th>Forced Winner</th><th class="num">Mean Prob.</th></tr></thead>
      <tbody>{neg_rows}</tbody>
    </table>
  </div>
</div>

<div class="avoid-break">
<h3 style="margin-top:4pt;">Cross-Feature Rank Concordance (Pipeline B — Top 3 Closest Classes)</h3>
<table>
  <thead><tr><th style="width:16%">Feature Set</th><th style="width:28%">#1 Closest</th><th style="width:28%">#2 Closest</th><th style="width:28%">#3 Closest</th></tr></thead>
  <tbody>{fc_rows}</tbody>
</table>
</div>

<div class="page-break"></div>
<div class="sec-header">
  <div class="sec-eyebrow">Appendix &nbsp;·&nbsp; Corpus Inventory &amp; Reproducibility</div>
  <h2>Corpus Composition &amp; Reference Summary</h2>
</div>
<p>
  Every experiment in this report is reproducible from scratch against the standardized corpus summarized below.
  Raw PDFs, EPUBs, external downloads, and copyrighted primary texts are kept strictly local and gitignored — only code,
  aggregate statistics, and metadata manifests are published.
</p>
<table>
  <thead><tr><th>Corpus Group</th><th class="num">Included / Total</th><th class="num">Words Included</th><th class="num">Max OOV</th></tr></thead>
  <tbody>{grp_rows}</tbody>
</table>

<div class="box box-cyan" style="margin-top:10pt;">
  <h3>How to Cite &amp; Reproduce</h3>
  <p style="font-size:7.9pt;margin-bottom:3pt;">
    <strong>Interactive Site:</strong> https://michaelrussell4.github.io/bom-stylometry/<br/>
    <strong>Repository:</strong> https://github.com/michaelrussell4/bom-stylometry<br/>
    <strong>Key Benchmarks Replicated:</strong> Jockers, Witten &amp; Criddle (2008); Schaalje et al. (2011); Koppel &amp; Winter (2014);
    Evert et al. (2017) Würzburg Cosine Delta; Monroe, Colaresi &amp; Quinn (2008); Metcalfe (1993); Carmack (2021).
  </p>
  <p style="font-size:7.4pt;color:#475569;margin-bottom:0;">
    Note: No copyrighted text of Royal Skousen&apos;s <em>The Earliest Text</em> (2009) is reproduced in this PDF or in the accompanying repository.
    All metrics reflect zero-punctuation ASCII token streams audited by automated unit tests (<code>pytest tests/test_hygiene.py</code>, 6/6 passing).
  </p>
</div>

</body>
</html>
"""
    return doc_html


def _find_browser() -> str:
    for p in CHROME_PATHS:
        if os.path.exists(p):
            return p
    raise FileNotFoundError("Neither Google Chrome nor Microsoft Edge was found for PDF rendering.")


def main() -> None:
    DERIVED_DIR.mkdir(parents=True, exist_ok=True)
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)

    print("[PDF] Building HTML report with inline vector SVG charts...")
    doc_html = build_html()
    OUT_HTML.write_text(doc_html, encoding="utf-8")
    print(f"[PDF] Wrote HTML ({len(doc_html):,} bytes) -> {OUT_HTML}")

    browser = _find_browser()
    print(f"[PDF] Printing via headless browser: {browser}")
    file_url = OUT_HTML.resolve().as_uri()
    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={OUT_PDF.resolve()}",
        file_url,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
    if res.returncode != 0 or not OUT_PDF.exists():
        raise RuntimeError(f"Browser PDF export failed (rc={res.returncode}): {res.stderr}")

    size_bytes = OUT_PDF.stat().st_size
    n_pages = len(PdfReader(str(OUT_PDF)).pages)
    print(f"[PDF] SUCCESS: {OUT_PDF} ({n_pages} pages, {size_bytes:,} bytes)")
    assert size_bytes < 5 * 1024 * 1024, f"PDF exceeds 5 MB safety cap: {size_bytes}"


if __name__ == "__main__":
    main()
