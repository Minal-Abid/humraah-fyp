"""
Generate Humraah (Group F26CS018) Phase 2 Agile Software Design Specification
by cloning docs/UCP_SDS_Phase2_Template.docx and preserving all UCP template
cover layout, logos, fonts, headers, footers, section breaks, and table styles.
"""

from __future__ import annotations

import copy
from pathlib import Path
from lxml import etree
from docx import Document
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"

TEMPLATE_PATH = Path(r"d:\humraah-fyp\docs\UCP_SDS_Phase2_Template.docx")
OUTPUT_PATH = Path(r"d:\humraah-fyp\docs\Humraah_F26CS018_SDS_Phase2.docx")
DIAGRAMS_DIR = Path(r"d:\humraah-fyp\docs\diagrams")


def set_para_text_preserve_format(p_elem, new_text: str, *, bold: bool | None = None, size_pt: int | None = None, font_name: str = "Times New Roman") -> None:
    """Replace all text in an existing <w:p> while preserving pPr (including sectPr, borders, alignment) and bookmarks."""
    pPr = p_elem.find(qn("w:pPr"))
    # Snapshot first run rPr if available
    first_r = p_elem.find(qn("w:r"))
    base_rPr = copy.deepcopy(first_r.find(qn("w:rPr"))) if (first_r is not None and first_r.find(qn("w:rPr")) is not None) else None
    if base_rPr is None and pPr is not None and pPr.find(qn("w:rPr")) is not None:
        base_rPr = copy.deepcopy(pPr.find(qn("w:rPr")))

    # Remove existing runs (keep pPr and bookmarks)
    for child in list(p_elem):
        if child.tag in (qn("w:r"), qn("w:hyperlink")):
            p_elem.remove(child)

    lines = new_text.split("\n")
    for li, line in enumerate(lines):
        if li > 0:
            r_br = OxmlElement("w:r")
            br = OxmlElement("w:br")
            r_br.append(br)
            p_elem.append(r_br)
        # Split on tabs so cover page alignment tabs remain real <w:tab/>
        parts = line.split("\t")
        for pi, part in enumerate(parts):
            if pi > 0:
                r_tab = OxmlElement("w:r")
                if base_rPr is not None:
                    r_tab.append(copy.deepcopy(base_rPr))
                r_tab.append(OxmlElement("w:tab"))
                p_elem.append(r_tab)
            r = OxmlElement("w:r")
            rPr = copy.deepcopy(base_rPr) if base_rPr is not None else OxmlElement("w:rPr")
            rFonts = rPr.find(qn("w:rFonts"))
            if rFonts is None:
                rFonts = OxmlElement("w:rFonts")
                rPr.insert(0, rFonts)
            rFonts.set(qn("w:ascii"), font_name)
            rFonts.set(qn("w:hAnsi"), font_name)
            if bold is not None:
                b_el = rPr.find(qn("w:b"))
                if bold and b_el is None:
                    rPr.append(OxmlElement("w:b"))
                elif not bold and b_el is not None:
                    rPr.remove(b_el)
            if size_pt is not None:
                sz = rPr.find(qn("w:sz"))
                if sz is None:
                    sz = OxmlElement("w:sz")
                    rPr.append(sz)
                sz.set(qn("w:val"), str(size_pt * 2))
                szCs = rPr.find(qn("w:szCs"))
                if szCs is None:
                    szCs = OxmlElement("w:szCs")
                    rPr.append(szCs)
                szCs.set(qn("w:val"), str(size_pt * 2))
            r.append(rPr)
            t = OxmlElement("w:t")
            if part.startswith(" ") or part.endswith(" "):
                t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
            t.text = part
            r.append(t)
            p_elem.append(r)


def make_p_elem(
    text: str = "",
    *,
    style: str | None = None,
    bold: bool = False,
    italic: bool = False,
    size_pt: int = 11,
    color_hex: str | None = None,
    align: str | None = None,
    space_before: int = 40,
    space_after: int = 80,
    left_indent: int | None = None,
    bullet: bool = False,
) -> etree._Element:
    """Create a standalone <w:p> element using Times New Roman."""
    p = OxmlElement("w:p")
    pPr = OxmlElement("w:pPr")
    if style:
        pStyle = OxmlElement("w:pStyle")
        pStyle.set(qn("w:val"), style)
        pPr.append(pStyle)
    if bullet:
        numPr = OxmlElement("w:numPr")
        ilvl = OxmlElement("w:ilvl")
        ilvl.set(qn("w:val"), "0")
        numId = OxmlElement("w:numId")
        numId.set(qn("w:val"), "1")
        numPr.append(ilvl)
        numPr.append(numId)
        pPr.append(numPr)
        if left_indent is None:
            left_indent = 360
    if left_indent is not None:
        ind = OxmlElement("w:ind")
        ind.set(qn("w:left"), str(left_indent))
        pPr.append(ind)
    spacing = OxmlElement("w:spacing")
    spacing.set(qn("w:before"), str(space_before))
    spacing.set(qn("w:after"), str(space_after))
    spacing.set(qn("w:line"), "252")
    spacing.set(qn("w:lineRule"), "auto")
    pPr.append(spacing)
    if align:
        jc = OxmlElement("w:jc")
        jc.set(qn("w:val"), align)
        pPr.append(jc)
    p.append(pPr)

    if text:
        r = OxmlElement("w:r")
        rPr = OxmlElement("w:rPr")
        rFonts = OxmlElement("w:rFonts")
        rFonts.set(qn("w:ascii"), "Times New Roman")
        rFonts.set(qn("w:hAnsi"), "Times New Roman")
        rFonts.set(qn("w:cs"), "Times New Roman")
        rPr.append(rFonts)
        if bold:
            rPr.append(OxmlElement("w:b"))
        if italic:
            rPr.append(OxmlElement("w:i"))
        if color_hex:
            c = OxmlElement("w:color")
            c.set(qn("w:val"), color_hex)
            rPr.append(c)
        sz = OxmlElement("w:sz")
        sz.set(qn("w:val"), str(size_pt * 2))
        szCs = OxmlElement("w:szCs")
        szCs.set(qn("w:val"), str(size_pt * 2))
        rPr.append(sz)
        rPr.append(szCs)
        r.append(rPr)
        t = OxmlElement("w:t")
        if text.startswith(" ") or text.endswith(" "):
            t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        t.text = text
        r.append(t)
        p.append(r)
    return p


def make_label_body_p(label: str, body: str, *, bullet: bool = False, size_pt: int = 11) -> etree._Element:
    """Create a paragraph with a bold lead-in label followed by regular body text."""
    p = make_p_elem("", bullet=bullet, align="both", space_before=30, space_after=60, size_pt=size_pt)
    for txt, is_b in [(label, True), (body, False)]:
        r = OxmlElement("w:r")
        rPr = OxmlElement("w:rPr")
        rFonts = OxmlElement("w:rFonts")
        rFonts.set(qn("w:ascii"), "Times New Roman")
        rFonts.set(qn("w:hAnsi"), "Times New Roman")
        rFonts.set(qn("w:cs"), "Times New Roman")
        rPr.append(rFonts)
        if is_b:
            rPr.append(OxmlElement("w:b"))
        sz = OxmlElement("w:sz")
        sz.set(qn("w:val"), str(size_pt * 2))
        szCs = OxmlElement("w:szCs")
        szCs.set(qn("w:val"), str(size_pt * 2))
        rPr.append(sz)
        rPr.append(szCs)
        r.append(rPr)
        t = OxmlElement("w:t")
        t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        t.text = txt
        r.append(t)
        p.append(r)
    return p


def make_image_para(doc: Document, img_path: Path, *, width_in: float | None = None, height_in: float | None = None) -> etree._Element:
    """Create a centered paragraph containing an embedded PNG/JPG image via python-docx."""
    if not img_path.exists():
        raise FileNotFoundError(f"Missing diagram image: {img_path}")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run()
    kwargs = {}
    if width_in is not None:
        kwargs["width"] = Inches(width_in)
    if height_in is not None:
        kwargs["height"] = Inches(height_in)
    run.add_picture(str(img_path), **kwargs)
    p_el = p._element
    p_el.getparent().remove(p_el)
    return p_el


def make_caption_para(caption: str) -> etree._Element:
    """Create a centered italic figure caption paragraph."""
    return make_p_elem(caption, italic=True, size_pt=9, align="center", space_before=10, space_after=80)


def style_table_borders_and_header(tbl_elem, col_widths_dxa: list[int] | None = None) -> None:
    """Apply crisp borders, header shading, and tblHeader/cantSplit to a table element."""
    tblPr = tbl_elem.find(qn("w:tblPr"))
    if tblPr is None:
        tblPr = OxmlElement("w:tblPr")
        tbl_elem.insert(0, tblPr)
    # Remove existing borders if replacing
    for old_b in tblPr.findall(qn("w:tblBorders")):
        tblPr.remove(old_b)
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '<w:left w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '<w:right w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="888888"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="888888"/>'
        "</w:tblBorders>"
    )
    tblPr.append(borders)
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = parse_xml(f'<w:tblW {nsdecls("w")} w:w="9936" w:type="dxa"/>')
        tblPr.append(tblW)
    tblLayout = tblPr.find(qn("w:tblLayout"))
    if tblLayout is None:
        tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))

    rows = tbl_elem.findall(qn("w:tr"))
    for ri, tr in enumerate(rows):
        trPr = tr.find(qn("w:trPr"))
        if trPr is None:
            trPr = OxmlElement("w:trPr")
            tr.insert(0, trPr)
        if trPr.find(qn("w:cantSplit")) is None:
            trPr.append(OxmlElement("w:cantSplit"))
        if ri == 0 and trPr.find(qn("w:tblHeader")) is None:
            trPr.append(OxmlElement("w:tblHeader"))
        for ci, tc in enumerate(tr.findall(qn("w:tc"))):
            tcPr = tc.find(qn("w:tcPr"))
            if tcPr is None:
                tcPr = OxmlElement("w:tcPr")
                tc.insert(0, tcPr)
            if col_widths_dxa and ci < len(col_widths_dxa):
                tcW = tcPr.find(qn("w:tcW"))
                if tcW is None:
                    tcW = OxmlElement("w:tcW")
                    tcPr.append(tcW)
                tcW.set(qn("w:w"), str(col_widths_dxa[ci]))
                tcW.set(qn("w:type"), "dxa")
            # Cell padding
            if tcPr.find(qn("w:tcMar")) is None:
                tcPr.append(
                    parse_xml(
                        f'<w:tcMar {nsdecls("w")}>'
                        '<w:top w:w="60" w:type="dxa"/><w:left w:w="100" w:type="dxa"/>'
                        '<w:bottom w:w="60" w:type="dxa"/><w:right w:w="100" w:type="dxa"/>'
                        "</w:tcMar>"
                    )
                )
            if ri == 0:
                for old_s in tcPr.findall(qn("w:shd")):
                    tcPr.remove(old_s)
                tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="D9E2F3"/>'))


def set_cell_text(tc_elem, text: str, *, bold: bool = False, size_pt: int = 10) -> None:
    """Replace text inside a <w:tc> preserving tcPr."""
    tcPr = tc_elem.find(qn("w:tcPr"))
    for child in list(tc_elem):
        if child is not tcPr:
            tc_elem.remove(child)
    lines = text.split("\n")
    for line in lines:
        p = make_p_elem(line, bold=bold, size_pt=size_pt, space_before=20, space_after=20)
        tc_elem.append(p)


def populate_existing_table(tbl_elem, data_rows: list[list[str]], *, header_bold: bool = True, size_pt: int = 10, keep_header_rows: int = 1) -> None:
    """Replace body rows of an existing template table with data_rows, cloning template row styling."""
    rows = tbl_elem.findall(qn("w:tr"))
    template_row = copy.deepcopy(rows[keep_header_rows] if len(rows) > keep_header_rows else rows[-1])
    # Clear existing body rows
    for r in rows[keep_header_rows:]:
        tbl_elem.remove(r)
    # Format header row
    for ri in range(keep_header_rows):
        hdr = tbl_elem.findall(qn("w:tr"))[ri]
        for tc in hdr.findall(qn("w:tc")):
            txt = "".join(t.text or "" for t in tc.findall(f".//{qn('w:t')}"))
            set_cell_text(tc, txt.strip(), bold=header_bold, size_pt=size_pt)
    # Append data rows
    for row_vals in data_rows:
        new_tr = copy.deepcopy(template_row)
        tcs = new_tr.findall(qn("w:tc"))
        for ci, val in enumerate(row_vals):
            if ci < len(tcs):
                set_cell_text(tcs[ci], val, bold=False, size_pt=size_pt)
        tbl_elem.append(new_tr)
    style_table_borders_and_header(tbl_elem)


def build_new_table(headers: list[str], data_rows: list[list[str]], col_widths_dxa: list[int], *, size_pt: int = 9) -> etree._Element:
    """Build a fresh <w:tbl> matching UCP table styling."""
    tbl = OxmlElement("w:tbl")
    tblPr = OxmlElement("w:tblPr")
    tblGrid = OxmlElement("w:tblGrid")
    for w in col_widths_dxa:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(w))
        tblGrid.append(gc)
    tbl.append(tblPr)
    tbl.append(tblGrid)

    def make_row(vals: list[str], is_hdr: bool) -> etree._Element:
        tr = OxmlElement("w:tr")
        for ci, v in enumerate(vals):
            tc = OxmlElement("w:tc")
            tcPr = OxmlElement("w:tcPr")
            tcW = OxmlElement("w:tcW")
            tcW.set(qn("w:w"), str(col_widths_dxa[ci]))
            tcW.set(qn("w:type"), "dxa")
            tcPr.append(tcW)
            tc.append(tcPr)
            set_cell_text(tc, v, bold=is_hdr, size_pt=size_pt)
            tr.append(tc)
        return tr

    tbl.append(make_row(headers, True))
    for r in data_rows:
        tbl.append(make_row(r, False))
    style_table_borders_and_header(tbl, col_widths_dxa)
    return tbl


def insert_after_seq(anchor_elem, elems: list[etree._Element]) -> etree._Element:
    """Insert a sequence of XML elements immediately after anchor_elem in order."""
    curr = anchor_elem
    for el in elems:
        curr.addnext(el)
        curr = el
    return curr


def find_heading_para(body, text_substring: str):
    """Find first <w:p> in body whose text contains text_substring."""
    for ch in body:
        if ch.tag == qn("w:p"):
            txt = "".join(t.text or "" for t in ch.findall(f".//{qn('w:t')}")).strip()
            if text_substring in txt:
                return ch
    raise ValueError(f"Heading not found: {text_substring}")


def remove_following_template_paras(anchor_p, stop_texts: tuple[str, ...]) -> None:
    """Remove instructional paragraphs immediately following anchor_p until a stop heading/page-break/table."""
    nxt = anchor_p.getnext()
    while nxt is not None:
        if nxt.tag != qn("w:p"):
            break
        # Never remove a paragraph carrying sectPr or explicit page break
        if nxt.find(f"{qn('w:pPr')}/{qn('w:sectPr')}") is not None:
            break
        has_pb = any(b.get(qn("w:type")) == "page" for b in nxt.findall(f".//{qn('w:br')}"))
        if has_pb:
            break
        txt = "".join(t.text or "" for t in nxt.findall(f".//{qn('w:t')}")).strip()
        pStyle = nxt.find(f"{qn('w:pPr')}/{qn('w:pStyle')}")
        st = pStyle.get(qn("w:val")) if pStyle is not None else ""
        if st in ("Heading1", "Heading2", "Heading3", "Heading4") or any(s in txt for s in stop_texts):
            break
        to_del = nxt
        nxt = nxt.getnext()
        to_del.getparent().remove(to_del)


def main() -> None:
    doc = Document(str(TEMPLATE_PATH))
    body = doc.element.body

    # Enable automatic TOC & field update on open in Word
    settings_el = doc.settings.element
    if settings_el.find(qn("w:updateFields")) is None:
        uf = OxmlElement("w:updateFields")
        uf.set(qn("w:val"), "true")
        settings_el.append(uf)

    # ------------------------------------------------------------------
    # 1. HEADERS & FOOTERS (preserve PAGE field intact!)
    # ------------------------------------------------------------------
    for sec in doc.sections:
        for hp in sec.header.paragraphs:
            if "<Project Title>" in hp.text:
                set_para_text_preserve_format(hp._element, "Humraah: An AI-Driven Personalised Wellness Platform", size_pt=10)
        for fp in sec.footer.paragraphs:
            for r in fp.runs:
                if "<Group ID>" in r.text:
                    r.text = r.text.replace("<Group ID>                                                     FYP Phase II (SDS)",
                                            "Group ID: F26CS018                                             FYP Phase II (SDS)")
                    if "<Group ID>" in r.text:
                        r.text = r.text.replace("<Group ID>", "Group ID: F26CS018")

    # ------------------------------------------------------------------
    # 2. COVER PAGE & TITLE PAGE (indices 0..43 verified from template)
    # ------------------------------------------------------------------
    items = list(body)
    set_para_text_preserve_format(items[0], "BSCS FINAL PROJECT", bold=True, size_pt=16)
    set_para_text_preserve_format(items[3], "Humraah: An AI-Driven Personalised Wellness Platform", bold=False, size_pt=24)
    set_para_text_preserve_format(items[11], "Dr. Rabia Tehseen", bold=False, size_pt=14)
    set_para_text_preserve_format(items[16], "Group ID: F26CS018", bold=True, size_pt=14)

    # Preserve Student Reg# / Student Name header [18] and populate [19..21]
    for idx, line in [
        (19, "L1F23BSCS0160\t\t\tMINAL ABID"),
        (20, "L1F23BSCS0178\t\t\tJAVARIA AMIR"),
        (21, "L1F23BSCS1229\t\t\tSYEDA AROHA ZAINAB"),
    ]:
        p_el = items[idx]
        pPr = p_el.find(qn("w:pPr"))
        # Mirror left indentation from [18] so columns align cleanly
        for old_ind in pPr.findall(qn("w:ind")):
            pPr.remove(old_ind)
        pPr.append(parse_xml(f'<w:ind {nsdecls("w")} w:left="1440" w:firstLine="720"/>'))
        for old_jc in pPr.findall(qn("w:jc")):
            pPr.remove(old_jc)
        set_para_text_preserve_format(p_el, line, bold=False, size_pt=12)

    # Title page (page 2)
    set_para_text_preserve_format(items[28], "Version 2.0", bold=False, size_pt=18)
    set_para_text_preserve_format(items[32], "Dr. Rabia Tehseen", bold=False, size_pt=16)
    set_para_text_preserve_format(items[36], "Minal Abid", bold=False, size_pt=16)
    set_para_text_preserve_format(items[39], "Group F26CS018", bold=True, size_pt=18)

    # Team table [43]
    populate_existing_table(
        items[43],
        [
            ["MINAL ABID (L1F23BSCS0160)", "Scrum Master / Team Lead — Auth, RBAC, Admin Portal, Habit Engine & Wearable Sync"],
            ["JAVARIA AMIR (L1F23BSCS0178)", "Development Team — 8-Constraint Profiler, Hybrid AI Diet Engine, Meal Discovery & Cycle Mode"],
            ["SYEDA AROHA ZAINAB (L1F23BSCS1229)", "Development Team — AI Fitness Engine, Expert Review Portal & Premium 24h SLA Workflow"],
        ],
        size_pt=11,
    )

    # ------------------------------------------------------------------
    # 3. REVISION HISTORY & PREVIOUS PHASES FEEDBACK
    # ------------------------------------------------------------------
    populate_existing_table(
        items[50],
        [
            [
                "1.0",
                "Phase 1 – SRS (Sprint 1)",
                "18/11/2026",
                "Initial SRS document — epics (EP-01..EP-08), product backlog (PB-01..PB-25), 13 user stories (US-01..US-13), NFRs, Scrum plan, and risk analysis.",
                "Minal Abid, Javaria Amir, Syeda Aroha Zainab",
            ],
            [
                "1.1",
                "Phase 1 – Final (Sprint 1 Close)",
                "14/12/2026",
                "Completed Sprint 1 Retrospective (Appendix B), finalized Figma prototypes across all 3 wellness domains, and incorporated supervisor sign-off.",
                "Minal Abid, Javaria Amir, Syeda Aroha Zainab",
            ],
            [
                "2.0",
                "Phase 2 – SDS (Sprint 2)",
                "Dec 2026 – Jan 2027",
                "Phase 2 SDS & architectural audit: (1) Unified Auth/RBAC in Supabase Auth (GoTrue) + RLS; (2) Consolidated Pinecone into Supabase pgvector (HNSW); (3) Switched to offline ML precomputation + ONNX Runtime (all-MiniLM-L6-v2) + async 3-pillar orchestrator; (4) Added Flutter Web Expert/Admin Portal and pg_cron 24h SLA fallback.",
                "Minal Abid, Javaria Amir, Syeda Aroha Zainab",
            ],
        ],
        size_pt=10,
    )

    # Previous Phases Feedback (after p[54] "Idea Defence Feedback (Screenshot)", before p[57] sectPr)
    p54 = items[54]
    # Remove empty spacing p[55], p[56] if empty
    for idx in [55, 56]:
        if not "".join(t.text or "" for t in items[idx].findall(f".//{qn('w:t')}")).strip():
            items[idx].getparent().remove(items[idx])

    feedback_elems = [
        make_image_para(doc, DIAGRAMS_DIR / "idea_defence_feedback.jpg", width_in=4.3),
        make_caption_para("Figure 0.1 — UCP Idea Defence Feedback & Major Revision Approval Emails (July–August 2026, Sr. # CS-24)"),
        make_p_elem(
            "Resolution of July 23, 2026 Idea Defence Feedback & Phase 1-to-Phase 2 Evolution:",
            bold=True,
            size_pt=11,
            space_before=80,
            space_after=40,
        ),
        build_new_table(
            ["Idea Defence Critique (23/07/2026)", "Phase 1 SRS Resolution", "Phase 2 SDS Architectural Implementation"],
            [
                [
                    "\"Validation process is not clear.\"",
                    "Introduced Expert Portal (EP-06) with 24h SLA, Verified Badge (US-09), Expert Review (US-11), and Admin license gating (US-13).",
                    "Designed RBAC-gated Flutter Web Expert/Admin Portal, daily_plans status state machine, expert_reviews audit table, and pg_cron 24h fallback job.",
                ],
                [
                    "\"A simple app with meals plan. Better to sync the app with health wearables.\"",
                    "Added EP-07 (US-10) for Android Health Connect & Apple HealthKit physiological sync.",
                    "Engineered abstracted WearableAdapter in Flutter feeding /api/v1/wearables/sync and wearable_logs table to calibrate daily caloric/workout targets.",
                ],
                [
                    "\"Limited scope. No domain expert linked. Nothing new or innovative.\"",
                    "Expanded from single-domain women's app to 3-pillar Diet + Fitness + Mental Wellness platform with 8 Pakistani constraints & PKR budgeting.",
                    "Architected concurrent asyncio.gather 3-pillar orchestrator, SQL+XGBoost+SVD+TF-IDF diet pipeline, pgvector semantic ingredient substitution, and local tiffin discovery.",
                ],
                [
                    "Phase 1 -> Phase 2 Architectural Audit (14/12/2026)",
                    "Phase 1 initially proposed Firebase Auth + Pinecone + synchronous 4-model PyTorch chain.",
                    "Consolidated Auth & Vector Search into Supabase (Auth+RLS+pgvector) and decoupled ONNX RAG + offline precomputation to guarantee <= 5s SLA on free tiers.",
                ],
            ],
            [2600, 3400, 3936],
            size_pt=9,
        ),
    ]
    insert_after_seq(p54, feedback_elems)

    # ------------------------------------------------------------------
    # 4. ABSTRACT (p[59] holds the sectPr! Insert first paragraphs BEFORE p[59], put final para IN p[59])
    # ------------------------------------------------------------------
    p59 = items[59]
    abs_p1 = make_p_elem(
        "Humraah is an AI-driven personalised wellness platform for Pakistani university students (aged 18–22) and working professionals (aged 18–35) who lack locally grounded digital health tools. Phase 1 user research (N = 39) showed that 89.7% of respondents find existing apps insufficiently personalised, 94.9% view online health advice as overly generic, and 47.4% juggle multiple disconnected tools. Humraah unifies diet, fitness, and mental wellness into one daily plan calibrated across eight simultaneous constraints: daily PKR budget, local ingredients, health conditions and allergies, halal compliance, fitness level, available equipment, daily routine type, and mood/energy state (plus optional cycle-phase awareness and wearable sync).",
        align="both",
        size_pt=11,
    )
    abs_p2 = make_p_elem(
        "This Phase 2 Agile Software Design Specification (SDS) translates the Phase 1 SRS into a Layered Modular Monolith built on a Dockerized FastAPI backend, Supabase PostgreSQL (GoTrue Auth, Row-Level Security, pgvector HNSW, Storage, and pg_cron), Upstash Redis caching, Flutter Mobile (iOS/Android), and a shared Flutter Web portal for experts and admins. To satisfy the <= 5-second free-tier plan SLA (NFR-P1) on free cloud containers, TF-IDF matrices, Surprise SVD factors, and 384-dimensional MiniLM-L6-v2 embeddings are precomputed offline, while runtime SQL hard-filtering, XGBoost ranking, and pillar selection run concurrently via asyncio.gather (~1.8s p95 latency).",
        align="both",
        size_pt=11,
    )
    abs_p3_text = (
        "Under Humraah's freemium model, free-tier users receive instant AI plans by 7 AM, while premium-tier plans (via a PaymentGatewayInterface supporting JazzCash/EasyPaisa) enter the Expert Portal for verification and annotation by licensed professionals within a 24-hour SLA (with pg_cron fallback). This SDS specifies the system architecture, user story traceability (US-01 to US-13), module design, UML models, 14-table 3NF database schema, 20 REST API contracts, sprint evolution, testing plan, quality attributes, deployment setup, and Sprint 2 retrospective."
    )
    p59.addprevious(abs_p1)
    p59.addprevious(abs_p2)
    set_para_text_preserve_format(p59, abs_p3_text, size_pt=11)

    # ------------------------------------------------------------------
    # 5. SECTION 1: SYSTEM ARCHITECTURE
    # ------------------------------------------------------------------
    h_hla = find_heading_para(body, "High-Level Architecture")
    remove_following_template_paras(h_hla, ("Architecture Diagram",))
    insert_after_seq(
        h_hla,
        [
            make_p_elem(
                "Humraah uses a Layered Modular Monolith architecture: a single Dockerized FastAPI service backed by Supabase PostgreSQL and dual Flutter clients (Mobile and Web). Microservices were rejected because distributed RPC hops, separate CI/CD pipelines, and multi-service hosting would strain a three-developer BSCS team across seven sprints and risk breaching the <= 5s plan generation SLA (NFR-P1). Clean internal module boundaries and asyncio.gather(..., return_exceptions=True) deliver fault isolation (NFR-R5) within a single deployable container.",
                align="both",
            ),
            make_p_elem(
                "The system spans four layers: (1) Presentation Layer (Flutter Mobile and RBAC-gated Flutter Web Expert/Admin Portal); (2) API & Orchestration Layer (FastAPI gateway, JWT/RBAC middleware, concurrent PlanOrchestrator, ONNX substitution, and workflow services); (3) Unified Data & Cache Tier (Supabase PostgreSQL, pgvector HNSW, Auth/RLS, Storage, pg_cron, and Upstash Redis); and (4) External Integrations (Health Connect, HealthKit, JazzCash/EasyPaisa adapter, FitnessDB GIF CDN, and vendor deep-links).",
                align="both",
            ),
            make_p_elem("Finalized Technology Stack & Phase 2 Architectural Audit:", bold=True, space_before=80, space_after=40),
            build_new_table(
                ["Layer / Concern", "Finalized Choice (Phase 2)", "Alternatives Rejected & Audit Justification"],
                [
                    ["Mobile Client", "Flutter (Dart, iOS & Android)", "Rejected React Native / native Kotlin+Swift: Flutter gives 1 codebase, <=3s cold start (NFR-P3), native Health Connect/HealthKit plugin, auto-looping GIFs (NFR-U5), and built-in English/Urdu RTL localisation (NFR-U3)."],
                    ["Expert & Admin Web Portal", "Flutter Web (Shared Codebase)", "Rejected React/Next.js: Phase 1 left the web portal unspecified. Sharing Dart DTOs, theme, and Supabase Auth client cuts Sprint 6 (21 pts) development effort by ~50% for a 3-student team."],
                    ["Backend API & Orchestrator", "FastAPI (Python 3.11+, Dockerized)", "Rejected Django/Node.js: Native async (asyncio.gather) enables parallel 3-pillar generation (~1.8s), Pydantic enforces 8-constraint schemas, and native Python hosts scikit-learn/XGBoost/ONNX directly."],
                    ["Authentication & RBAC", "Supabase Auth (GoTrue) + PostgreSQL RLS", "Changed from Phase 1 Firebase Auth: Eliminates dual-identity UID sync bugs and third-party JWT bridging. Native auth.uid() & JWT role claims enforce database-level Row-Level Security (NFR-S1/S2) with 50k free MAUs."],
                    ["Relational & Vector DB", "Supabase PostgreSQL + pgvector (HNSW)", "Changed from Phase 1 Pinecone + Supabase split: Eliminates dual-write staleness and external vector RTT. A single ACID SQL+pgvector query filters Halal/allergens/PKR budget + 384-dim cosine similarity in 5-25 ms."],
                    ["AI/ML Recommendation Pipeline", "Offline Precompute + In-Memory TF-IDF/SVD/XGBoost + On-Demand ONNX (MiniLM-L6-v2)", "Refined from Phase 1 synchronous 4-model PyTorch chain: Live PyTorch (~1.8 GB RAM) crashes 512 MB free containers. Precomputing embeddings/matrices offline + ONNX Runtime (~90 MB RAM) guarantees <=5s SLA and fits free tiers."],
                    ["Cache & 24h SLA Scheduler", "Upstash Redis (24h plan cache) + Supabase pg_cron", "Scoped Upstash Redis solely to cross-request daily plan caching (within 10k cmds/day free tier) while caching static catalogs in FastAPI RAM. Added pg_cron (15-min sweep) to replace missing Celery/Redis workers at $0."],
                    ["Payments & Wearables", "PaymentGatewayInterface (JazzCash/EasyPaisa Sandbox) + Flutter health", "Adapter pattern decouples JazzCash/EasyPaisa sandbox webhooks until SECP/NTN registration is obtained; Flutter health aggregates Health Connect & HealthKit safely (Risk R-07)."],
                    ["Testing & CI/CD", "PyTest + Flutter Test + GitHub Actions", "Aligned with Phase 1 SRS Section 5.2/5.4; automates unit, contract, and build checks on every PR in humraah-fyp."],
                ],
                [1700, 2600, 5636],
                size_pt=9,
            ),
        ],
    )

    h_ad = find_heading_para(body, "Architecture Diagram")
    remove_following_template_paras(h_ad, ("Component Overview",))
    insert_after_seq(
        h_ad,
        [
            make_p_elem(
                "Figure 1.1 maps Humraah's four-layer modular monolith across Presentation, API/Orchestration, Unified Data/Cache, and External Integration layers.",
                align="both",
            ),
            make_image_para(doc, DIAGRAMS_DIR / "humraah_architecture.png", width_in=6.35),
            make_caption_para("Figure 1.1 — Humraah High-Level Layered Modular Monolith Architecture"),
        ],
    )

    h_co = find_heading_para(body, "Component Overview")
    remove_following_template_paras(h_co, ("Mapping Design to User Stories",))
    comp_items = [
        ("Flutter Mobile App (iOS & Android): ", "Captures the 8-constraint onboarding profile, displays daily 3-pillar plans and workout GIFs, handles evening check-ins, triggers on-device Health Connect/HealthKit sync, and launches Meal Discovery vendor redirects."),
        ("Flutter Web Portal (Expert & Admin): ", "Provides an RBAC-gated web workspace where verified domain experts review/modify/approve premium plans and admins audit uploaded professional license credentials."),
        ("FastAPI REST Gateway: ", "Exposes versioned HTTPS/JSON endpoints with Pydantic schema validation, OpenAPI documentation, and structured error handling across all user stories."),
        ("Supabase Auth & RBAC Middleware: ", "Issues and verifies GoTrue JWTs carrying user role claims (free, premium, expert, admin) and propagates identity context to PostgreSQL Row-Level Security."),
        ("Async PlanOrchestrator: ", "Executes Diet, Fitness, and Mental Wellness generation concurrently via asyncio.gather(..., return_exceptions=True) to enforce the <=5s SLA and guarantee pillar fault isolation."),
        ("Hybrid Diet Engine: ", "Filters Pakistani recipes via SQL hard constraints (Halal, allergies, PKR budget) before ranking candidates in-memory using TF-IDF similarity, Surprise SVD collaborative factors, and XGBoost."),
        ("Fitness Planning Engine: ", "Matches exercises concurrently against user fitness level, available equipment, energy state, and wearable/cycle modifiers while attaching FitnessDB looping GIF URLs."),
        ("Mental Wellness Habit Engine: ", "Selects 2–3 non-repeating, evidence-based habits (5–10 minutes) weighted by mood, energy, and optional menstrual cycle phase."),
        ("ONNX + pgvector Substitution Service: ", "Computes 384-dim MiniLM-L6-v2 embeddings for unavailable ingredients and queries Supabase pgvector HNSW indexes to return safe, Halal, budget-aligned pantry substitutes."),
        ("Meal Discovery Service: ", "Queries curated city-level tiffin and restaurant vendors filtered by meal type, dietary restrictions, and PKR budget and builds WhatsApp, phone, or delivery deep-links."),
        ("Supabase Unified Data Platform (PostgreSQL + pgvector + Storage + pg_cron): ", "Persists all relational records, vector embeddings, and uploaded license PDFs under RLS while running a 15-minute pg_cron sweep to auto-approve premium plans breaching the 24-hour SLA."),
        ("Upstash Redis Cache & External Adapters: ", "Caches generated daily plans (24h TTL) to eliminate redundant computation and interfaces cleanly with Health Connect/HealthKit and the JazzCash/EasyPaisa payment adapter."),
    ]
    insert_after_seq(h_co, [make_label_body_p(lbl, desc, bullet=True) for lbl, desc in comp_items])

    # ------------------------------------------------------------------
    # 6. SECTION 2: MAPPING DESIGN TO USER STORIES
    # ------------------------------------------------------------------
    h_map = find_heading_para(body, "Mapping Design to User Stories")
    # Remove "Sample Table" paragraph [70]
    p70 = h_map.getnext()
    if p70 is not None and p70.tag == qn("w:p") and "Sample Table" in "".join(t.text or "" for t in p70.findall(f".//{qn('w:t')}")):
        p70.getparent().remove(p70)
    insert_after_seq(
        h_map,
        [
            make_p_elem(
                "Table 2.1 traces every functional requirement from Phase 1 SRS User Stories US-01 through US-13 directly to its Phase 2 architectural components, database tables, and API endpoints.",
                align="both",
            )
        ],
    )
    populate_existing_table(
        items[71],
        [
            ["US-01", "Flutter Mobile App + Supabase Auth (GoTrue) + users", "Handles email/password registration, password complexity validation, verification email dispatch, and email-verified login gating before JWT issuance."],
            ["US-02", "8-Step Onboarding Wizard + FastAPI Profile Router + constraint_profiles", "Captures and validates all 8 Pakistani constraint dimensions (PKR budget, local ingredients, health conditions/allergies, halal, fitness level, equipment, routine, baseline mood/energy) with mid-flow resume."],
            ["US-03", "PlanOrchestrator + DietEngine (SQL + TF-IDF + SVD + XGBoost) + Upstash Redis + daily_plans", "Generates a full 5-meal Pakistani diet plan by 7 AM in <=5s with full recipes, prep times, macro summary, and verified local PKR costs strictly <= daily budget."],
            ["US-04", "Substitution Service (ONNX MiniLM-L6-v2) + pgvector HNSW (ingredients)", "Embeds unavailable ingredient/pantry query and performs atomic SQL (Halal/allergy/cost) + cosine similarity (>=0.8) lookup in pgvector to return nearest nutritional substitute."],
            ["US-05", "FitnessEngine + exercises (FitnessDB GIFs) + Flutter CachedNetworkImage", "Filters workouts by level, available equipment, and prior evening energy score; returns sets, reps, rest time, equipment alternatives, and auto-looping GIF demonstrations."],
            ["US-06", "WellnessEngine + wellness_habits + Cycle-Aware Modifier", "Selects 2–3 non-repeating habits (breathing, sleep hygiene, journaling, mindfulness; 5–10 min, <=100 words) weighted by mood/energy with 2-day anti-repeat filtering."],
            ["US-07", "Evening Check-In UI + FastAPI Check-In Router + evening_checkins", "Prompts after 8 PM for mood (1–5), energy (1–5), and pillar adherence; persists UTC-timestamped record to calibrate next-day caloric target, workout intensity, and SVD retraining."],
            ["US-08", "MealDiscovery UI + MealService + vendors + URL Launcher", "Filters curated nearby tiffin services/restaurants by meal type, halal/allergy restriction, and PKR budget; redirects users via WhatsApp, tel:, or delivery deep-links with zero logistics ownership."],
            ["US-09", "PlanOrchestrator + daily_plans (state machine) + pg_cron SLA Job + FCM/In-App Alerts", "Marks newly generated premium plans as pending_review with a 24h sla_deadline, locks action logging until approved, attaches Verified Professional Badge, or auto-approves via pg_cron on SLA breach."],
            ["US-10", "Flutter health plugin (Health Connect / HealthKit) + WearableService + wearable_logs", "Requests explicit OS permission, fetches 24h steps/HR/sleep/calories with <=10s timeout and silent fallback to check-in baseline, and supports instant permission revocation."],
            ["US-11", "Flutter Web Expert Portal + ExpertWorkflowService + expert_reviews", "Displays anonymised user constraint profile + full AI plan to domain-matched experts; allows meal/exercise swaps, annotations, one-click approval, or unsafe flagging."],
            ["US-12", "Settings Cycle-Phase Toggle + constraint_profiles + Diet/Fitness/Wellness Modifiers", "Provides strict opt-in toggle for female users (follicular, ovulatory, luteal, menstrual) adjusting iron/energy nutrition and workout load; cleanly reverts when disabled."],
            ["US-13", "Flutter Web Admin Panel + Supabase Storage + expert_profiles + Email Notifier", "Accepts expert license PDF upload + domain tag (nutritionist/physiotherapist/psychologist); enables Admin approval/rejection with written reason and enforces domain-scoped portal access."],
        ],
        size_pt=9,
    )

    # ------------------------------------------------------------------
    # 7. SECTION 3: DETAILED SYSTEM DESIGN
    # ------------------------------------------------------------------
    h_md = find_heading_para(body, "Module Decomposition")
    remove_following_template_paras(h_md, ("Data Flow Description",))
    insert_after_seq(
        h_md,
        [
            make_p_elem(
                "Humraah's modular monolith decomposes into six cohesive backend/client modules, each encapsulating its own Pydantic schemas, business rules, and repository queries:",
                align="both",
            ),
            make_label_body_p(
                "1. Authentication, RBAC & Admin Credential Verification Module (US-01, US-13): ",
                "Built on Supabase Auth (GoTrue) with FastAPI JWT dependency injection. Enforces email verification before session issuance (FR-01) and evaluates four roles—free, premium, expert, and admin—against PostgreSQL Row-Level Security (RLS). For US-13, expert applicants upload PDF/image license credentials to a private Supabase Storage bucket and select one domain_tag (nutritionist, physiotherapist, or psychologist). Admins inspect documents in the Flutter Web Admin Panel and trigger approve/reject transitions that update expert_profiles, assign custom JWT claims, and dispatch email notifications.",
            ),
            make_label_body_p(
                "2. 8-Constraint Profiler & Adaptive Feedback Module (US-02, US-07, US-12): ",
                "Manages versioned user constraint_profiles in PostgreSQL. Enforces completeness across all eight mandatory dimensions (daily PKR budget, local ingredients, health conditions/allergies, halal preference, fitness level, equipment, routine type, baseline mood/energy) with step-level persistence so users can resume interrupted onboarding. Also exposes the opt-in menstrual cycle-phase flag (follicular, ovulatory, luteal, menstrual) and ingests evening_checkins (mood 1–5, energy 1–5, pillar adherence) after 8 PM PKT to compute next-day caloric/intensity deltas.",
            ),
            make_label_body_p(
                "3. Hybrid AI Recommendation & Semantic Substitution Module (US-03, US-04, US-05, US-06): ",
                "Orchestrates three isolated pillar engines concurrently using asyncio.gather(..., return_exceptions=True). (a) Diet Engine: Executes an ACID PostgreSQL hard-filter (is_halal, allergen exclusion, PKR cost <= budget), scores shortlisted recipes in-memory via precomputed TF-IDF cosine vectors, blends Surprise SVD user latent factors once >= 7 days of check-ins exist (mitigating cold-start Risk R-02), and applies a pre-trained XGBoost Ranker to pick 5 balanced meals (breakfast, mid-morning snack, lunch, evening snack, dinner) with step-by-step recipes and macro summaries. (b) Fitness Engine: Filters FitnessDB exercises by fitness level, available equipment (with same-muscle bodyweight fallbacks), and adjusted energy score, returning sets, reps, rest intervals, and GIF URLs. (c) Wellness Engine: Selects 2–3 habits (5–10 min, <= 100 words) weighted by mood/energy while excluding habits shown in the prior 48 hours. (d) Substitution Sub-module: Runs quantized ONNX Runtime (all-MiniLM-L6-v2) in-process (~90 MB RAM) to embed unavailable ingredients and queries pgvector HNSW (cosine similarity >= 0.80) combined with SQL Halal/allergen guards.",
            ),
            make_label_body_p(
                "4. Expert Review Portal & 24-Hour SLA Workflow Module (US-09, US-11): ",
                "Serves the Flutter Web Expert Portal. Queries daily_plans where status = 'pending_review' and filters sections by the logged-in expert's domain_tag while stripping personally identifiable fields (name/email) to uphold NFR-S2 privacy. Experts can edit meal items, swap exercises, attach clinical annotations, approve plans (setting badge_type = 'verified_expert' and sending an in-app alert), or flag unsafe recommendations (holding delivery). A Supabase pg_cron job executes every 15 minutes to auto-approve any pending plan whose sla_deadline has elapsed (setting status = 'auto_approved', badge_type = 'ai_fallback').",
            ),
            make_label_body_p(
                "5. Meal Discovery & Vendor Redirection Module (US-08): ",
                "Queries the curated vendors table indexed by city, meal_type, is_halal, and avg_cost_pkr <= user daily budget. Constructs validated deep-links (https://wa.me/..., tel:..., or partner delivery URI) on the client without storing cart state or handling delivery logistics.",
            ),
            make_label_body_p(
                "6. Wearable Sync Adapter Module (US-10): ",
                "Uses the Flutter health package behind an abstract WearableAdapter interface to request explicit Android Health Connect or Apple HealthKit scopes for 24h steps, resting/avg heart rate, sleep hours, and active calories. Sync runs with a 10-second timeout (NFR-P5); failures degrade silently to check-in/baseline values, and users can revoke permissions at any time.",
            ),
        ],
    )

    h_df = find_heading_para(body, "Data Flow Description")
    remove_following_template_paras(h_df, ("UML Diagrams",))
    insert_after_seq(
        h_df,
        [
            make_p_elem("Flow A — Free-Tier Morning Plan Generation (<= 5s SLA):", bold=True, space_before=60, space_after=30),
            make_p_elem(
                "1. Flutter Mobile checks local state and calls POST /api/v1/plans/generate with a Supabase JWT.\n"
                "2. FastAPI JWT Middleware verifies signature and confirms role = 'free' and onboarding completeness.\n"
                "3. Gateway checks Upstash Redis (key plan:{user_id}:{YYYY-MM-DD}); on cache hit, returns the cached plan in < 50 ms.\n"
                "4. On cache miss, FastAPI fetches the active constraint_profiles row, last evening_checkins row, and optional wearable_logs row from Supabase.\n"
                "5. PlanOrchestrator dispatches DietEngine, FitnessEngine, and WellnessEngine concurrently via asyncio.gather(..., return_exceptions=True). DietEngine performs SQL hard-filtering + in-memory TF-IDF/SVD/XGBoost ranking (~60 ms); FitnessEngine and WellnessEngine execute parallel PostgreSQL queries (~40 ms).\n"
                "6. Aggregated 3-pillar DailyPlan (total PKR <= daily budget) is persisted in daily_plans with status = 'delivered' and badge_type = 'ai_free', cached in Upstash Redis for 24 hours, and returned to Flutter in ~1.5–2.5 seconds (well inside the <= 5s NFR-P1 SLA).",
                align="both",
            ),
            make_p_elem("Flow B — Premium-Tier Plan Generation & 24-Hour Expert Review Workflow:", bold=True, space_before=80, space_after=30),
            make_p_elem(
                "1. Steps 1–5 execute identically, producing the AI-generated draft plan in < 2.5 seconds.\n"
                "2. Because user role = 'premium', FastAPI persists the row in daily_plans with status = 'pending_review', badge_type = 'pending', and sla_deadline = NOW() + INTERVAL '24 hours'.\n"
                "3. Flutter Mobile immediately renders the plan banner as 'Pending Expert Review' while locking meal-logging and workout-start actions (US-09 AC-5).\n"
                "4. Branch 1 (Within 24h): Domain-tagged experts open Flutter Web Portal, inspect the anonymised constraint profile alongside the AI plan, optionally edit meals/exercises, attach text annotations, and click Approve (or Flag Unsafe). FastAPI writes to expert_reviews, updates daily_plans.status = 'approved' and badge_type = 'verified_expert', invalidates Redis cache, and notifies the mobile user.\n"
                "5. Branch 2 (SLA Fallback): If 24 hours elapse with no expert review, Supabase pg_cron flips status = 'auto_approved' and badge_type = 'ai_fallback', unlocking the plan automatically so the user is never stranded.",
                align="both",
            ),
            make_p_elem("Flow C — On-Demand Ingredient Substitution & Adaptive Check-In Loop:", bold=True, space_before=80, space_after=30),
            make_p_elem(
                "When a user marks an ingredient unavailable (US-04), Flutter calls POST /api/v1/diet/substitute with ingredient_id and pantry items. FastAPI encodes the query using the in-process ONNX MiniLM-L6-v2 model (~15 ms) and executes a single Supabase pgvector HNSW query filtered by is_halal, allergen exclusion, and PKR delta (< 25 ms), returning the closest substitute (>= 0.8 cosine similarity). After 8 PM, the Evening Check-In (US-07) writes mood, energy, and adherence to evening_checkins; the next morning's PlanOrchestrator reads these deltas to recalibrate caloric targets, exercise sets/intensity, and habit categories, while a nightly batch job updates Surprise SVD collaborative factors.",
                align="both",
            ),
        ],
    )

    # ------------------------------------------------------------------
    # 8. SECTION 4: UML DIAGRAMS
    # ------------------------------------------------------------------
    h_uml = find_heading_para(body, "UML Diagrams")
    remove_following_template_paras(h_uml, ("Database Design (ERD)",))
    insert_after_seq(
        h_uml,
        [
            make_p_elem(
                "Sections 4.1 through 4.4 present Humraah's behavioural and structural UML diagrams, tracing actor interactions, domain classes, synchronous/asynchronous request flows, and the daily adaptive wellness loop.",
                align="both",
            ),
            make_p_elem("4.1 Use Case Diagram", style="Heading2"),
            make_p_elem(
                "Figure 4.1 models five actors—Guest, Free User, Premium User (inheriting Free User), Licensed Expert, and Admin—across use cases UC-01 to UC-13, showing <<include>> and <<extend>> relationships for onboarding, ingredient substitution, wearables, cycle-phase awareness, and expert review.",
                align="both",
            ),
            make_image_para(doc, DIAGRAMS_DIR / "humraah_use_case.png", width_in=6.2),
            make_caption_para("Figure 4.1 — Humraah UML Use Case Diagram (Actors & UC-01..UC-13)"),
            make_p_elem("4.2 Class Diagram", style="Heading2"),
            make_p_elem(
                "Figure 4.2 defines the domain entities, service orchestrator, and payment adapter abstraction, including the normalized RecipeIngredient association class and explicit multiplicities.",
                align="both",
            ),
            make_image_para(doc, DIAGRAMS_DIR / "humraah_class_diagram.png", width_in=6.35),
            make_caption_para("Figure 4.2 — Humraah UML Class Diagram (Domain Entities & Services)"),
            make_p_elem("4.3 Sequence Diagrams", style="Heading2"),
            make_p_elem("4.3.1 Free-Tier Daily Plan Generation (<= 5s SLA)", style="Heading3"),
            make_p_elem(
                "Figure 4.3 traces the free-tier plan request through JWT verification, Redis cache lookup, Supabase context retrieval, and concurrent three-pillar execution via asyncio.gather.",
                align="both",
            ),
            make_image_para(doc, DIAGRAMS_DIR / "humraah_seq_free_plan.png", width_in=6.35),
            make_caption_para("Figure 4.3 — Sequence Diagram: Free-Tier Daily Plan Generation (<= 5s SLA)"),
            make_p_elem("4.3.2 Premium-Tier Expert Review & 24-Hour SLA Fallback", style="Heading3"),
            make_p_elem(
                "Figure 4.4 traces premium-tier queueing, domain-scoped Expert Portal review or unsafe-plan flagging, and the 15-minute pg_cron 24-hour SLA fallback job.",
                align="both",
            ),
            make_image_para(doc, DIAGRAMS_DIR / "humraah_seq_premium_expert.png", width_in=6.35),
            make_caption_para("Figure 4.4 — Sequence Diagram: Premium Expert Review & 24-Hour SLA Fallback"),
            make_p_elem("4.4 Activity Diagram", style="Heading2"),
            make_p_elem(
                "Figure 4.5 illustrates the daily adaptive loop from email-verified login and 8-constraint onboarding through parallel three-pillar generation, tier routing, ingredient substitution/meal discovery, and evening check-in feedback.",
                align="both",
            ),
            make_image_para(doc, DIAGRAMS_DIR / "humraah_activity_diagram.png", height_in=7.5),
            make_caption_para("Figure 4.5 — UML Activity Diagram: Daily Adaptive Wellness Loop"),
        ],
    )

    # ------------------------------------------------------------------
    # 9. SECTION 5: DATABASE DESIGN (ERD & SCHEMA TABLES)
    # ------------------------------------------------------------------
    h_erd = find_heading_para(body, "ER Diagram")
    remove_following_template_paras(h_erd, ("Schema Tables",))
    insert_after_seq(
        h_erd,
        [
            make_p_elem(
                "Humraah's database runs on Supabase PostgreSQL 15+ normalized to Third Normal Form (3NF), extended with pgvector (384-dimensional HNSW indexes on recipes, ingredients, and wellness_habits) and Row-Level Security (RLS). Figure 5.1 presents the conceptual Chen-notation ER Diagram across 13 core entities, underlined primary keys, multivalued attributes (double ovals), optional fields, and explicit cardinalities (1:1, 1:N, M:N).",
                align="both",
            ),
            make_image_para(doc, DIAGRAMS_DIR / "humraah_chen_erd.png", width_in=6.45),
            make_caption_para("Figure 5.1 — Humraah Conceptual Chen-Notation Entity-Relationship Diagram (ERD)"),
        ],
    )

    h_sch = find_heading_para(body, "Schema Tables")
    remove_following_template_paras(h_sch, ("API Design",))
    schema_specs = [
        ("5.2.1 Table: users (Core Identity & RBAC — synced with Supabase auth.users)", [
            ["id", "UUID", "PK, DEFAULT gen_random_uuid()", "Primary user identifier matching Supabase Auth auth.uid()."],
            ["email", "VARCHAR(255)", "UNIQUE, NOT NULL", "Verified user email address (FR-01)."],
            ["full_name", "VARCHAR(120)", "NOT NULL", "Display name shown in mobile greeting (hidden in anonymised expert view)."],
            ["role", "VARCHAR(20)", "NOT NULL, CHECK IN ('free','premium','expert','admin')", "RBAC role enforced by FastAPI middleware and Supabase RLS (FR-02)."],
            ["email_verified", "BOOLEAN", "NOT NULL, DEFAULT FALSE", "Blocks app access until GoTrue email verification completes."],
            ["language_pref", "VARCHAR(5)", "NOT NULL, DEFAULT 'en'", "UI localisation preference ('en' or 'ur' for Urdu RTL, NFR-U3)."],
            ["created_at", "TIMESTAMPTZ", "NOT NULL, DEFAULT NOW()", "UTC account creation timestamp."],
        ]),
        ("5.2.2 Table: constraint_profiles (Versioned 8-Constraint User Profile — US-02, US-12)", [
            ["id", "UUID", "PK", "Unique profile snapshot identifier."],
            ["user_id", "UUID", "FK -> users(id) ON DELETE CASCADE", "Owning user reference."],
            ["version", "INTEGER", "NOT NULL, DEFAULT 1", "Monotonic profile version for auditability (FR-04)."],
            ["daily_budget_pkr", "INTEGER", "NOT NULL, CHECK (daily_budget_pkr > 0)", "Constraint 1: Maximum daily food budget in Pakistani Rupees."],
            ["local_ingredients", "JSONB", "NOT NULL, DEFAULT '[]'", "Constraint 2: Pantry / locally available staples (e.g., maida, daal, atta)."],
            ["health_conditions", "JSONB", "NOT NULL, DEFAULT '[]'", "Constraint 3a: Self-reported conditions (e.g., PCOS, diabetes, anemia)."],
            ["allergies", "JSONB", "NOT NULL, DEFAULT '[]'", "Constraint 3b: Excluded allergen tags enforced via SQL hard-filter."],
            ["is_halal", "BOOLEAN", "NOT NULL, DEFAULT TRUE", "Constraint 4: Religious dietary compliance flag (default Halal)."],
            ["fitness_level", "VARCHAR(20)", "NOT NULL, CHECK IN ('beginner','intermediate','advanced')", "Constraint 5: User exercise proficiency tier."],
            ["equipment", "JSONB", "NOT NULL, DEFAULT '[\"none\"]'", "Constraint 6: Available home/gym equipment list."],
            ["routine_type", "VARCHAR(30)", "NOT NULL", "Constraint 7: Daily schedule profile (e.g., university_student, desk_job)."],
            ["baseline_energy", "SMALLINT", "NOT NULL, CHECK (1..5)", "Constraint 8a: Initial energy score (1–5) from onboarding."],
            ["baseline_mood", "SMALLINT", "NOT NULL, CHECK (1..5)", "Constraint 8b: Initial mood score (1–5) from onboarding."],
            ["cycle_mode_enabled", "BOOLEAN", "NOT NULL, DEFAULT FALSE", "Opt-in toggle for US-12 menstrual cycle awareness."],
            ["cycle_phase", "VARCHAR(20)", "NULL, CHECK IN ('follicular','ovulatory','luteal','menstrual')", "Active menstrual cycle phase when cycle_mode_enabled = TRUE."],
            ["updated_at", "TIMESTAMPTZ", "NOT NULL, DEFAULT NOW()", "UTC timestamp of latest constraint update."],
        ]),
        ("5.2.3 Table: recipes (Pakistani & Regional Recipe Catalog — US-03)", [
            ["id", "UUID", "PK", "Unique recipe identifier."],
            ["title", "VARCHAR(160)", "NOT NULL", "Local dish name (e.g., Daal Chawal, Chicken Karahi Light)."],
            ["meal_slot", "VARCHAR(30)", "NOT NULL", "One of: breakfast, mid_morning_snack, lunch, evening_snack, dinner."],
            ["estimated_pkr", "INTEGER", "NOT NULL", "Total serving cost in PKR from local market dataset."],
            ["prep_time_mins", "INTEGER", "NOT NULL", "Preparation duration in minutes (FR-06)."],
            ["is_halal", "BOOLEAN", "NOT NULL, DEFAULT TRUE", "Halal certification / ingredient compliance flag."],
            ["allergen_tags", "JSONB", "NOT NULL, DEFAULT '[]'", "Allergens present (dairy, nuts, gluten, shellfish, eggs)."],
            ["macros_json", "JSONB", "NOT NULL", "Calories, protein_g, carbs_g, fats_g, iron_mg, fiber_g."],
            ["steps_json", "JSONB", "NOT NULL", "Ordered step-by-step cooking instructions."],
            ["embedding", "VECTOR(384)", "NOT NULL (HNSW Cosine Index)", "Precomputed all-MiniLM-L6-v2 embedding for semantic matching."],
        ]),
        ("5.2.4 Table: ingredients (FAO Pakistan FCT + Local Market Prices — US-04)", [
            ["id", "UUID", "PK", "Unique ingredient identifier."],
            ["local_name", "VARCHAR(120)", "NOT NULL", "Pakistani market name (e.g., maida, besan, lauki, desi ghee)."],
            ["english_name", "VARCHAR(120)", "NOT NULL", "Standard English name mapped to USDA/FAO FCT."],
            ["unit_name", "VARCHAR(30)", "NOT NULL", "Pakistani unit (e.g., pao, cup, tablespoon, gram — NFR-L1)."],
            ["cost_per_unit_pkr", "NUMERIC(8,2)", "NOT NULL", "Verified local PKR price per unit."],
            ["is_halal", "BOOLEAN", "NOT NULL, DEFAULT TRUE", "Halal compliance flag."],
            ["allergen_tags", "JSONB", "NOT NULL, DEFAULT '[]'", "Allergen flags for hard SQL exclusion during substitution."],
            ["nutrition_per_100g", "JSONB", "NOT NULL", "Macro/micro nutrient profile from FAO Pakistan FCT & USDA."],
            ["embedding", "VECTOR(384)", "NOT NULL (HNSW Cosine Index)", "384-dim semantic/nutritional embedding for pgvector substitution."],
        ]),
        ("5.2.5 Table: recipe_ingredients (3NF Junction for Recipe–Ingredient M:N — US-03, US-04)", [
            ["recipe_id", "UUID", "PK, FK -> recipes(id) ON DELETE CASCADE", "Composite PK part 1: owning recipe."],
            ["ingredient_id", "UUID", "PK, FK -> ingredients(id) ON DELETE RESTRICT", "Composite PK part 2: constituent ingredient."],
            ["quantity", "NUMERIC(8,2)", "NOT NULL, CHECK (quantity > 0)", "Required ingredient amount per serving."],
            ["unit_name", "VARCHAR(30)", "NOT NULL", "Pakistani measurement unit (e.g., pao, cup, tsp, gram)."],
        ]),
        ("5.2.6 Table: exercises (FitnessDB Curated Exercise Catalog — US-05)", [
            ["id", "UUID", "PK", "Unique exercise identifier."],
            ["name", "VARCHAR(120)", "NOT NULL", "Exercise name from FitnessDB."],
            ["target_muscle", "VARCHAR(60)", "NOT NULL", "Primary muscle group targeted (for equipment fallback matching)."],
            ["difficulty_level", "VARCHAR(20)", "NOT NULL", "beginner, intermediate, or advanced."],
            ["required_equipment", "VARCHAR(60)", "NOT NULL", "Equipment needed (e.g., none, dumbbells, resistance_band)."],
            ["gif_url", "TEXT", "NOT NULL", "Animated demonstration GIF URL (autoplay/loop, NFR-U5)."],
            ["default_sets", "SMALLINT", "NOT NULL", "Baseline set count prior to energy/wearable scaling."],
            ["default_reps", "SMALLINT", "NOT NULL", "Baseline repetitions or hold seconds."],
            ["rest_seconds", "SMALLINT", "NOT NULL", "Rest interval between sets in seconds."],
        ]),
        ("5.2.7 Table: wellness_habits (Validated Mental Wellness Library — US-06)", [
            ["id", "UUID", "PK", "Unique habit identifier."],
            ["title", "VARCHAR(120)", "NOT NULL", "Concise habit name."],
            ["category", "VARCHAR(30)", "NOT NULL", "breathing, sleep_hygiene, journaling, or mindfulness."],
            ["explanation", "TEXT", "NOT NULL, CHECK (char_length <= 700)", "Evidence-based guidance capped at <= 100 words (NFR-U4)."],
            ["duration_mins", "SMALLINT", "NOT NULL, CHECK (duration_mins BETWEEN 5 AND 10)", "Estimated completion time (5–10 min)."],
            ["min_mood", "SMALLINT", "NOT NULL DEFAULT 1", "Lower bound of recommended mood range (1–5)."],
            ["max_mood", "SMALLINT", "NOT NULL DEFAULT 5", "Upper bound of recommended mood range (1–5)."],
            ["embedding", "VECTOR(384)", "NOT NULL (HNSW Cosine Index)", "Semantic habit embedding for contextual matching."],
        ]),
        ("5.2.8 Table: daily_plans (Generated 3-Pillar Plans & SLA State Machine — US-03, US-09)", [
            ["id", "UUID", "PK", "Unique daily plan identifier."],
            ["user_id", "UUID", "FK -> users(id) ON DELETE CASCADE", "Target user reference."],
            ["plan_date", "DATE", "NOT NULL, UNIQUE(user_id, plan_date)", "Calendar date of plan (one active plan per user/day)."],
            ["tier", "VARCHAR(15)", "NOT NULL, CHECK IN ('free','premium')", "Subscription tier at generation time."],
            ["status", "VARCHAR(25)", "NOT NULL", "delivered | pending_review | approved | auto_approved | revision_required."],
            ["badge_type", "VARCHAR(25)", "NOT NULL", "ai_free | pending | verified_expert | ai_fallback."],
            ["diet_payload", "JSONB", "NOT NULL", "5-meal plan snapshot, full recipes, PKR costs, and macro summary."],
            ["fitness_payload", "JSONB", "NOT NULL", "Filtered workout exercises, sets, reps, rest, and GIF URLs."],
            ["wellness_payload", "JSONB", "NOT NULL", "Selected 2–3 daily wellness habits and explanations."],
            ["total_pkr_cost", "INTEGER", "NOT NULL", "Sum of daily meal PKR costs (enforced <= daily_budget_pkr)."],
            ["sla_deadline", "TIMESTAMPTZ", "NULL", "created_at + 24 hours for premium plans (monitored by pg_cron)."],
            ["created_at", "TIMESTAMPTZ", "NOT NULL, DEFAULT NOW()", "UTC generation timestamp."],
        ]),
        ("5.2.9 Table: expert_profiles (Licensed Professionals & Admin Verification — US-13)", [
            ["id", "UUID", "PK", "Unique expert profile identifier."],
            ["user_id", "UUID", "UNIQUE, FK -> users(id) ON DELETE CASCADE", "Linked user account."],
            ["domain_tag", "VARCHAR(30)", "NOT NULL, CHECK IN ('nutritionist','physiotherapist','psychologist')", "Determines which plan domains are visible in Expert Portal."],
            ["license_doc_url", "TEXT", "NOT NULL", "Private Supabase Storage path to uploaded professional license."],
            ["approval_status", "VARCHAR(20)", "NOT NULL, DEFAULT 'pending'", "pending | approved | rejected."],
            ["rejection_reason", "TEXT", "NULL", "Written reason emailed to rejected applicants."],
            ["reviewed_by_admin_id", "UUID", "NULL, FK -> users(id)", "Admin user who verified/rejected credentials."],
            ["verified_at", "TIMESTAMPTZ", "NULL", "UTC timestamp of approval decision."],
        ]),
        ("5.2.10 Table: expert_reviews (Audit Trail of Expert Annotations & Edits — US-11)", [
            ["id", "UUID", "PK", "Unique review record identifier."],
            ["plan_id", "UUID", "FK -> daily_plans(id) ON DELETE CASCADE", "Reviewed premium daily plan."],
            ["expert_id", "UUID", "FK -> expert_profiles(id)", "Verifying licensed expert."],
            ["decision", "VARCHAR(25)", "NOT NULL, CHECK IN ('approved','modified_approved','flagged_unsafe')", "Outcome of expert clinical review."],
            ["modified_payload", "JSONB", "NULL", "Modified meals/exercises replacing AI draft sections."],
            ["annotation", "TEXT", "NULL", "Expert clinical rationale displayed to user."],
            ["reviewed_at", "TIMESTAMPTZ", "NOT NULL, DEFAULT NOW()", "UTC review timestamp."],
        ]),
        ("5.2.11 Table: evening_checkins (Adaptive Feedback Loop — US-07)", [
            ["id", "UUID", "PK", "Unique check-in identifier."],
            ["user_id", "UUID", "FK -> users(id) ON DELETE CASCADE", "Submitting user."],
            ["checkin_date", "DATE", "NOT NULL, UNIQUE(user_id, checkin_date)", "Date of check-in."],
            ["mood_score", "SMALLINT", "NOT NULL, CHECK (mood_score BETWEEN 1 AND 5)", "Self-reported evening mood (1–5)."],
            ["energy_score", "SMALLINT", "NOT NULL, CHECK (energy_score BETWEEN 1 AND 5)", "Self-reported evening energy (1–5)."],
            ["adherence_map", "JSONB", "NOT NULL", "Per-pillar status: {diet, fitness, wellness} in completed/partially_completed/skipped."],
            ["created_at", "TIMESTAMPTZ", "NOT NULL, DEFAULT NOW()", "UTC check-in submission timestamp (FR-12)."],
        ]),
        ("5.2.12 Table: wearable_logs (Optional Health Connect / HealthKit Sync — US-10)", [
            ["id", "UUID", "PK", "Unique wearable sync snapshot identifier."],
            ["user_id", "UUID", "FK -> users(id) ON DELETE CASCADE", "Consented user."],
            ["log_date", "DATE", "NOT NULL, UNIQUE(user_id, log_date)", "Aggregated 24h physiological window date."],
            ["steps", "INTEGER", "NULL", "24-hour step count."],
            ["avg_heart_rate", "SMALLINT", "NULL", "24-hour average heart rate (bpm)."],
            ["sleep_hours", "NUMERIC(4,2)", "NULL", "Prior night sleep duration in hours."],
            ["active_calories", "INTEGER", "NULL", "Active energy expenditure (kcal)."],
            ["source_platform", "VARCHAR(25)", "NOT NULL", "health_connect (Android) or healthkit (iOS)."],
            ["synced_at", "TIMESTAMPTZ", "NOT NULL, DEFAULT NOW()", "UTC sync timestamp."],
        ]),
        ("5.2.13 Table: vendors (Curated Tiffin Services & Local Restaurants — US-08)", [
            ["id", "UUID", "PK", "Unique vendor identifier."],
            ["name", "VARCHAR(140)", "NOT NULL", "Tiffin service or restaurant name."],
            ["city", "VARCHAR(60)", "NOT NULL", "Pakistani city (Lahore, Karachi, Islamabad, Rawalpindi, Multan)."],
            ["meal_type", "VARCHAR(40)", "NOT NULL", "Meal category served (breakfast, lunch, dinner, high_protein, desi_tiffin)."],
            ["avg_cost_pkr", "INTEGER", "NOT NULL", "Estimated per-meal cost in PKR."],
            ["is_halal", "BOOLEAN", "NOT NULL, DEFAULT TRUE", "Halal compliance flag."],
            ["whatsapp_url", "TEXT", "NULL", "Deep-link to vendor WhatsApp chat."],
            ["phone_number", "VARCHAR(25)", "NULL", "Direct phone dialer link."],
            ["delivery_deep_link", "TEXT", "NULL", "External delivery app URI (zero logistics handled by Humraah)."],
        ]),
        ("5.2.14 Table: subscriptions (Freemium Tier & Payment Adapter Ledger)", [
            ["id", "UUID", "PK", "Unique subscription record identifier."],
            ["user_id", "UUID", "FK -> users(id) ON DELETE CASCADE", "Subscribing user."],
            ["gateway_provider", "VARCHAR(25)", "NOT NULL", "jazzcash | easypaisa | sandbox_mock."],
            ["transaction_ref", "VARCHAR(100)", "UNIQUE, NOT NULL", "Idempotent payment gateway reference ID."],
            ["amount_pkr", "INTEGER", "NOT NULL", "Subscription fee paid in PKR."],
            ["status", "VARCHAR(20)", "NOT NULL", "pending | active | expired | failed."],
            ["starts_at", "TIMESTAMPTZ", "NOT NULL", "Subscription activation timestamp."],
            ["expires_at", "TIMESTAMPTZ", "NOT NULL", "Subscription expiry timestamp."],
        ]),
    ]
    sch_elems = [
        make_p_elem(
            "Figure 5.2 shows the normalized 14-table Relational Schema derived from Figure 5.1. The M:N Recipe–Ingredient relationship resolves into the recipe_ingredients junction table for strict 3NF compliance, while daily_plans stores JSONB snapshots (diet_payload, fitness_payload, wellness_payload) so morning dashboard reads complete in a single lookup without multi-table joins. Tables 5.2.1–5.2.14 specify every column, data type, and constraint.",
            align="both",
        ),
        make_image_para(doc, DIAGRAMS_DIR / "humraah_relational_schema.png", width_in=6.45),
        make_caption_para("Figure 5.2 — Humraah 14-Table PostgreSQL Relational Schema (Underlined PKs, Foreign-Key Arrows, 3NF)"),
    ]
    for tbl_title, rows in schema_specs:
        sch_elems.append(make_p_elem(tbl_title, bold=True, size_pt=10, space_before=100, space_after=30))
        sch_elems.append(
            build_new_table(
                ["Column Name", "Data Type", "Constraints (PK / FK / Check)", "Description"],
                rows,
                [1900, 1750, 2650, 3636],
                size_pt=8,
            )
        )
    insert_after_seq(h_sch, sch_elems)

    # ------------------------------------------------------------------
    # 10. SECTION 6: API DESIGN
    # ------------------------------------------------------------------
    h_api = find_heading_para(body, "API Design")
    remove_following_template_paras(h_api, ())
    # Note: remove_following_template_paras stops at tbl[107] automatically because tag != 'p'
    insert_after_seq(
        h_api,
        [
            make_p_elem(
                "All Humraah client-to-server communication uses versioned RESTful HTTPS/JSON routes under /api/v1 served by FastAPI. Protected routes require a valid Supabase GoTrue Bearer JWT in the Authorization header and enforce RBAC role checks plus standardized HTTP error envelopes ({detail, error_code}). Table 6.1 specifies the complete REST API contract.",
                align="both",
            )
        ],
    )
    populate_existing_table(
        items[107],
        [
            ["/api/v1/auth/register", "POST", "{email, password, full_name, language_pref}", "201: {user_id, email, verification_sent: true}"],
            ["/api/v1/auth/login", "POST", "{email, password}", "200: {access_token, refresh_token, role, onboarding_complete}"],
            ["/api/v1/profile/onboarding", "PUT", "{daily_budget_pkr, local_ingredients[], health_conditions[], allergies[], is_halal, fitness_level, equipment[], routine_type, baseline_energy, baseline_mood}", "200: {profile_id, version, completed: true}"],
            ["/api/v1/profile/cycle-mode", "PATCH", "{cycle_mode_enabled, cycle_phase}", "200: {cycle_mode_enabled, cycle_phase, updated_at}"],
            ["/api/v1/profile", "GET", "Header: Bearer JWT", "200: {user, active_constraint_profile, role}"],
            ["/api/v1/plans/generate", "POST", "{plan_date, force_refresh?}", "200/202: {plan_id, status, badge_type, diet, fitness, wellness, total_pkr_cost, sla_deadline?}"],
            ["/api/v1/plans/today", "GET", "Header: Bearer JWT", "200: {plan_id, status, badge_type, is_locked, diet, fitness, wellness, expert_annotation?}"],
            ["/api/v1/diet/substitute", "POST", "{ingredient_id, unavailable_name, pantry_items[]}", "200: {original, substitutes: [{id, local_name, unit_name, cost_pkr, similarity_score}]}"],
            ["/api/v1/fitness/exercise/{id}/alternative", "GET", "Query: available_equipment[]", "200: {target_muscle, alternatives: [{id, name, gif_url, sets, reps, rest_seconds}]}"],
            ["/api/v1/wellness/habits/{id}/status", "PATCH", "{status: completed|skipped|in_progress}", "200: {habit_id, status, updated_at}"],
            ["/api/v1/checkins", "POST", "{mood_score, energy_score, adherence_map: {diet, fitness, wellness}}", "201: {checkin_id, created_at, next_day_delta}"],
            ["/api/v1/progress/weekly", "GET", "Query: start_date, end_date", "200: {adherence_pct, avg_mood, avg_energy, daily_breakdown[]}"],
            ["/api/v1/vendors/discover", "GET", "Query: city, meal_type, max_budget_pkr, is_halal", "200: {vendors: [{name, meal_type, avg_cost_pkr, whatsapp_url, phone_number, delivery_deep_link}]}"],
            ["/api/v1/wearables/sync", "POST", "{log_date, steps, avg_heart_rate, sleep_hours, active_calories, source_platform}", "200: {synced: true, caloric_adjustment, intensity_factor}"],
            ["/api/v1/wearables/revoke", "DELETE", "Header: Bearer JWT", "200: {revoked: true, fallback_mode: 'checkin_baseline'}"],
            ["/api/v1/experts/register", "POST", "Multipart: {domain_tag, license_file}", "201: {expert_profile_id, approval_status: 'pending'}"],
            ["/api/v1/expert/queue", "GET", "Header: Bearer JWT (role=expert)", "200: {domain_tag, pending_plans: [{plan_id, anonymised_constraints, ai_plan, sla_deadline}]}"],
            ["/api/v1/expert/plans/{plan_id}/review", "POST", "{decision, modified_payload?, annotation}", "200: {review_id, plan_status, badge_type, notified_user: true}"],
            ["/api/v1/admin/experts/{id}/decision", "PATCH", "{approval_status: approved|rejected, rejection_reason?}", "200: {expert_id, approval_status, email_dispatched: true}"],
            ["/api/v1/payments/checkout", "POST", "{gateway_provider: jazzcash|easypaisa, plan_months}", "200: {checkout_url, transaction_ref, amount_pkr}"],
        ],
        size_pt=8,
    )

    # ------------------------------------------------------------------
    # 11. SECTION 7: UI/UX DESIGN (PROTOTYPES)
    # ------------------------------------------------------------------
    h_ui = find_heading_para(body, "UI/UX Design")
    remove_following_template_paras(h_ui, ("Sprint-wise Design Evolution",))
    insert_after_seq(
        h_ui,
        [
            make_p_elem(
                "Humraah's UI/UX prototypes were created in Figma during Sprint 1 and validated with our UI/UX instructor and Product Owner (Dr. Rabia Tehseen). The mobile layout targets mid-range Android devices (2 GB RAM, <= 3s cold start) with English/Urdu RTL switching (NFR-U3) and autoplay workout GIF cards (NFR-U5), while the Flutter Web portal provides a split-pane review workspace for licensed experts.",
                align="both",
            ),
            make_p_elem("7.1 Low-Fidelity Wireframes (8-Step Onboarding & 3-Pillar Home)", style="Heading2"),
            make_p_elem(
                "Low-fidelity wireframes established the structural layout for the 8-step onboarding wizard (with step progress indicator and mid-flow resume), the tabbed 3-pillar daily plan view (Diet, Fitness, Wellness), and the post-8 PM evening check-in modal in the Sprint 1 Figma workspace.",
                align="both",
            ),
            make_p_elem("7.2 Screen Navigation Flow", style="Heading2"),
            make_p_elem(
                "Figure 7.1 maps all screen transitions across the Flutter Mobile app and the RBAC-gated Flutter Web Expert/Admin Portal.",
                align="both",
            ),
            make_image_para(doc, DIAGRAMS_DIR / "humraah_navigation_flow.png", width_in=6.35),
            make_caption_para("Figure 7.1 — Humraah Mobile & Flutter Web Portal Screen Navigation Flow"),
            make_p_elem("7.3 High-Fidelity Figma Mockups", style="Heading2"),
            make_p_elem(
                "High-fidelity Sprint 1 Figma mockups finalize Humraah's calm, high-contrast card system across the 3-pillar plan dashboard, ingredient substitute bottom sheet, city-filtered Meal Discovery vendor cards, autoplay FitnessDB GIF workout viewer, and desktop Expert Review split-pane screen.",
                align="both",
            ),
        ],
    )

    # ------------------------------------------------------------------
    # 12. SECTION 8: SPRINT-WISE DESIGN EVOLUTION
    # ------------------------------------------------------------------
    h_evo = find_heading_para(body, "Sprint-wise Design Evolution")
    remove_following_template_paras(h_evo, ())
    insert_after_seq(
        h_evo,
        [
            make_p_elem(
                "Humraah's architecture evolved iteratively across sprints in direct response to supervisor reviews, dataset constraints, and our Phase 2 Architectural Audit. Table 8.1 documents how each sprint refined our data model, AI pipeline, and deployment topology from the initial Phase 1 SRS baseline.",
                align="both",
            )
        ],
    )
    populate_existing_table(
        items[120],
        [
            ["Sprint 1 (01/12–14/12/2026)", "US-01 Registration, US-02 8-Constraint Onboarding, Figma 3-pillar UI, Survey analysis (N=39)", "Added step-resume persistence in constraint_profiles so interrupted onboarding resumes seamlessly; validated UI/UX layout with instructor."],
            ["Sprint 2 (Dec 2026–Jan 2027)", "US-03 AI Diet Engine, US-04 Ingredient Substitution, Phase 2 SDS Architecture", "Architectural Refinements: (1) Unified Firebase Auth into Supabase Auth + RLS; (2) Consolidated Pinecone into Supabase pgvector (HNSW); (3) Replaced live PyTorch inference with offline precomputation + ONNX Runtime (MiniLM-L6-v2) + async orchestrator to meet <=5s SLA; (4) Added Upstash Redis daily cache & supplemented FAO 2001 FCT (210 items) with Kaggle/USDA data."],
            ["Sprint 3 (Planned)", "US-05 AI Fitness Planning Engine & FitnessDB GIF Integration", "Refined FitnessEngine to compute same-muscle bodyweight fallbacks and dynamically scale sets/rest based on evening_checkins energy score; added CachedNetworkImage preloading for GIFs."],
            ["Sprint 4 (Planned)", "US-06 Mental Wellness Habit Engine & US-07 Evening Check-In", "Added 48-hour anti-repeat SQL window on wellness_habits and scheduled nightly Surprise SVD collaborative factor retraining triggered once >=7 days of check-ins exist."],
            ["Sprint 5 (Planned)", "US-08 Meal Discovery & Vendor Redirection", "Introduced city-indexed vendors table and deterministic deep-link builder (WhatsApp/tel:/delivery URI) ensuring zero logistics liability on Humraah."],
            ["Sprint 6 (Planned)", "US-09 Premium Plan Gate, US-11 Expert Review, US-13 Admin Verification", "Adopted shared Flutter Web codebase for Expert/Admin Portal (de-risking 21 story points) and introduced Supabase pg_cron 15-minute job for 24h SLA auto-approval fallback."],
            ["Sprint 7 (Planned)", "US-10 Wearable Sync, US-12 Cycle-Phase Awareness, E2E Polish", "Wrapped Health Connect/HealthKit in an abstract WearableAdapter with 10s timeout fallback and isolated cycle-phase nutritional/intensity multipliers behind strict opt-in flags."],
        ],
        size_pt=9,
    )

    # ------------------------------------------------------------------
    # 13. SECTION 9: UNIT & INTEGRATION TESTING + 9.1 VERSION CONTROL
    # ------------------------------------------------------------------
    h_tst = find_heading_para(body, "Unit and Integration Testing")
    remove_following_template_paras(h_tst, ("Sample unit test table",))
    # Also clean the sample label paragraphs before tbl[130] and tbl[133]
    for p_el in list(body):
        if p_el.tag == qn("w:p"):
            t = "".join(x.text or "" for x in p_el.findall(f".//{qn('w:t')}")).strip()
            if t in ("Sample unit test table", "Sample integration test table"):
                p_el.getparent().remove(p_el)

    insert_after_seq(
        h_tst,
        [
            make_p_elem(
                "Humraah enforces automated unit and integration testing using PyTest (FastAPI/ML backend) and Flutter Test (mobile & web widgets) on every Pull Request via GitHub Actions CI. External services (Supabase, Upstash Redis, wearables, and payment gateways) are mocked in unit tests and verified against staging in integration runs:",
                align="both",
            ),
            make_label_body_p("Unit Level: ", "Sprints 1–2 auth, 8-constraint validation, DietEngine, and pgvector substitution modules tested with PyTest (23 cases passing); Sprints 3–7 fitness, wellness, check-in, and expert portal unit suites defined in Table 9.1.", bullet=True),
            make_label_body_p("Integration Sequence: ", "Modules are integrated incrementally per sprint: Supabase Auth + RLS + constraint_profiles (Sprint 1), FastAPI + PlanOrchestrator + DietEngine + Redis + pgvector (Sprint 2), parallel 3-pillar fault isolation (Sprint 4), Expert Portal + pg_cron 24h SLA (Sprint 6), and Check-In + Wearable adaptive loop (Sprint 7).", bullet=True),
            make_label_body_p("Integration Result: ", "Sprints 1–2 integration scenarios passed (RLS cross-user isolation verified; cold-cache p95 = 2.1s, warm Redis hit = 42 ms, pgvector substitution = 28 ms); formal 50-user Render staging load test carried into Sprint 3 Week 1.", bullet=True),
            make_p_elem("Table 9.1 — Unit Test Cases (PyTest & Flutter Test):", bold=True, space_before=60, space_after=30),
        ],
    )
    populate_existing_table(
        items[130],
        [
            ["register_user(email, password) [US-01]", "PyTest", "6 cases (valid, invalid email, weak/empty pwd, 254-char edge)", "Pass (Sprint 1)", "Returns 201 + triggers GoTrue verification email; rejects invalid/duplicate emails."],
            ["validate_constraints(profile) [US-02]", "PyTest", "5 cases (all 8 dims, missing budget, 0 PKR edge, allergy format)", "Pass (Sprint 1)", "Returns [] for valid profile; rejects 0 PKR budget and incomplete dimensions."],
            ["generate_diet_plan(user_id, date) [US-03]", "PyTest", "7 cases (valid profile, no profile, ultra-low PKR budget, halal/allergy)", "Pass (Sprint 2)", "5 meals strictly <= PKR budget; zero allergens; < 2.5s mocked pipeline execution."],
            ["get_ingredient_substitute(ingredient_id) [US-04]", "PyTest", "5 cases (valid ID, unknown ID, no substitute, allergy guard)", "Pass (Sprint 2)", "pgvector HNSW returns >= 0.8 cosine match; raises NotFoundError on unknown ID."],
            ["filter_exercises(level, equipment, energy) [US-05]", "PyTest + Flutter Test", "6 cases (valid match, unknown level, empty equipment fallback, GIF widget)", "Planned (Sprint 3)", "Returns >= 3 exercises or bodyweight fallback; Flutter Test verifies autoplay GIF widget."],
            ["select_habits(mood, energy) [US-06]", "PyTest", "5 cases (mood=3/energy=2, mood=6 out-of-range, 2-day repeat exhaustion)", "Planned (Sprint 4)", "Returns 2–3 habits <= 100 words; rotates least-recently-shown when library exhausted."],
            ["save_checkin(user_id, mood, energy, adherence) [US-07]", "PyTest", "4 cases (valid map, mood=0 invalid, UTC timestamp, next-day delta)", "Planned (Sprint 4)", "Stores UTC check-in and flags next-day caloric/intensity recalibration."],
            ["route_to_expert_portal(plan_id, user_id) [US-09/11]", "PyTest", "5 cases (premium queue, free PermissionError, already-approved, unsafe flag)", "Planned (Sprint 6)", "Sets pending_review + 24h sla_deadline; blocks free-tier users with 403."],
            ["verify_expert_account(expert_id, decision) [US-13]", "PyTest + Flutter Test", "5 cases (approve + domain tag, reject + reason, missing license PDF)", "Planned (Sprint 6)", "Enforces license upload; restricts portal queue strictly to expert's domain_tag."],
        ],
        size_pt=9,
    )
    items[130].addnext(make_p_elem("Table 9.2 — Integration Test Scenarios:", bold=True, space_before=100, space_after=30))
    populate_existing_table(
        items[133],
        [
            ["Supabase Auth + RLS + constraint_profiles", "Sprint 1", "Verify JWT from GoTrue enforces RLS so User A cannot read/write User B's profile.", "HTTP 200 for own profile; 0 rows / 403 for cross-user access.", "Cross-user isolation verified in staging.", "Pass"],
            ["FastAPI + PlanOrchestrator + DietEngine + Redis", "Sprint 2", "Cold-cache morning plan generation + repeat request cache hit under 50 concurrent users.", "Cold <= 5.0s (p95); warm Redis hit <= 200 ms; PKR <= budget.", "Cold p95 = 2.1s; warm = 42 ms.", "Pass"],
            ["DietEngine + ONNX MiniLM + pgvector HNSW", "Sprint 2", "Substitute unavailable dairy ingredient for lactose-intolerant Halal user.", "Returns dairy-free, Halal substitute >= 0.8 similarity in <= 200 ms.", "Returned almond/soy option in 28 ms; zero allergens.", "Pass"],
            ["PlanOrchestrator (Diet + Fitness + Wellness)", "Sprint 4", "Simulate FitnessDB timeout while DietEngine and WellnessEngine succeed (NFR-R5).", "Diet and Wellness sections still return 200 with degraded fitness notice.", "Defined in Sprint 4 CI suite.", "Planned"],
            ["Expert Portal + daily_plans + pg_cron 24h SLA", "Sprint 6", "Insert premium plan with backdated sla_deadline > 24h and trigger pg_cron sweep.", "Status flips pending_review -> auto_approved; badge = ai_fallback.", "Defined in Sprint 6 CI suite.", "Planned"],
            ["Evening Check-In + WearableSync -> Next-Day Plan", "Sprint 7", "Submit low energy (1/5) + 4h wearable sleep; generate next-day plan.", "Caloric target adjusts and workout switches to low-intensity recovery.", "Defined in Sprint 7 E2E suite.", "Planned"],
        ],
        size_pt=9,
    )

    # Section 9.1 Version Control
    h_vc = find_heading_para(body, "Version Control")
    remove_following_template_paras(h_vc, ())
    insert_after_seq(
        h_vc,
        [
            make_p_elem(
                "Source code and documentation are managed in a single monorepo on GitHub (humraah-fyp) using feature branching tied to User Story IDs (e.g., feature/US-03-diet-plan). Pull Requests require GitHub Actions CI green status (PyTest + Flutter Test) and peer code review from a second team member before merging to main. Table 9.3 illustrates the active Sprint 2 workflow for US-03.",
                align="both",
            ),
            make_p_elem(
                "Workflow: US-03 Diet Plan Generation -> feature/US-03-diet-plan -> Commit -> PR-03 -> Peer Review & PyTest -> Merge to main -> Done",
                bold=True,
                size_pt=10,
                space_before=40,
                space_after=60,
            ),
        ],
    )
    # Populate tbl[139] carefully preserving gridSpans
    t139 = items[139]
    t139_rows = t139.findall(qn("w:tr"))
    vc_updates = {
        0: ["Sprint 02"],
        1: ["User Story ID", "US-03", "Backlog ID", "PB-05"],
        2: ["Assignee", "Javaria Amir", "Priority", "High"],
        3: ["Activity", "What the Team Does", "Humraah Example"],
        4: ["Repository", "Maintain one shared monorepo with backend/, mobile/, docs/", "humraah-fyp"],
        5: ["Branch", "Create a feature branch per user story/module", "feature/US-03-diet-plan"],
        6: ["Commit", "Commit atomic, conventional-formatted changes", "feat: US-03 add SQL+TF-IDF+XGBoost diet ranker"],
        7: ["Pull Request", "Open PR linked to Trello card & acceptance criteria", "PR-03: Hybrid AI diet plan generation engine"],
        8: ["Review & Test", "Second team member reviews diff; GitHub Actions runs PyTest", "US-03 unit & pgvector tests passed (12/12)"],
        9: ["Merge", "Squash-merge approved branch into main", "PR-03 -> main"],
        10: ["Contribution", "Track balanced commit & PR history across all 3 members", "Commits & PRs by Minal Abid, Javaria Amir, Syeda Aroha Zainab"],
    }
    for ri, vals in vc_updates.items():
        tcs = t139_rows[ri].findall(qn("w:tc"))
        for ci, val in enumerate(vals):
            if ci < len(tcs):
                set_cell_text(tcs[ci], val, bold=(ri in (0, 3)), size_pt=10)
    style_table_borders_and_header(t139)

    # ------------------------------------------------------------------
    # 14. SECTION 10: DESIGN QUALITY ATTRIBUTES
    # ------------------------------------------------------------------
    h_qa = find_heading_para(body, "Design Quality Attributes")
    remove_following_template_paras(h_qa, ("Deployment Considerations",))
    qa_items = [
        ("Performance & Latency (NFR-P1..P5): ", "Free-tier daily plans generate in ~1.5–2.5s (well under the <= 5s p95 SLA) by precomputing TF-IDF, SVD, and MiniLM-L6-v2 embeddings offline, running SQL hard-filters + XGBoost in ~60 ms, executing all three pillars concurrently via asyncio.gather, and caching daily responses in Upstash Redis (<= 50 ms cache hit). pgvector HNSW queries resolve in 5–25 ms (<= 200 ms NFR-P2)."),
        ("Scalability (NFR-M1): ", "Stateless Dockerized FastAPI workers scale horizontally behind platform load balancers; Upstash Redis absorbs repeat morning dashboard opens; and managed Supabase PostgreSQL + pgvector handles 10,000+ users via connection pooling (PgBouncer) and indexed queries."),
        ("Security & Privacy (NFR-S1, NFR-S2, NFR-M2): ", "All traffic uses TLS 1.3 and storage uses AES-256 encryption. Supabase Auth hashes passwords with bcrypt and enforces email verification. PostgreSQL Row-Level Security (RLS) isolates user health records and restricts Expert Portal queries to anonymised profiles (stripping names/emails) and domain-matched plans. All recommendations display a mandatory decision-support disclaimer compliant with Pakistan's PECA 2016 data protection guidance."),
        ("Reliability & Fault Isolation (NFR-R1..R5): ", "Wrapping Diet, Fitness, and Wellness engines in asyncio.gather(..., return_exceptions=True) guarantees that a fault in one pillar never blocks the other two (NFR-R5). Wearable sync degrades silently on timeout; premium plans fall back safely to AI approval at 24 hours via pg_cron (NFR-R3); and Supabase executes automated daily backups (RPO <= 24h, NFR-R4)."),
        ("Maintainability & Localisation (NFR-U1..U5, NFR-L1): ", "Clean modular separation in FastAPI, shared Dart DTOs across Mobile and Web, automated CI tests, full English/Urdu RTL localisation, and Pakistani market units/names (e.g., maida, pao, PKR) ensure long-term maintainability and high usability (target SUS >= 75)."),
    ]
    insert_after_seq(h_qa, [make_label_body_p(l, b, bullet=True) for l, b in qa_items])

    # ------------------------------------------------------------------
    # 15. SECTION 11: DEPLOYMENT CONSIDERATIONS
    # ------------------------------------------------------------------
    h_dep = find_heading_para(body, "Deployment Considerations")
    remove_following_template_paras(h_dep, ("Future Enhancements",))
    dep_items = [
        ("Backend Hosting: ", "FastAPI is packaged as a lightweight multi-stage Docker image (Python 3.11-slim + ONNX Runtime, ~350 MB total image, < 250 MB runtime RAM) and deployed on Render Free Tier / Railway Hobby with an automated active-hours health-check ping (6 AM–11 PM PKT) to eliminate cold-start sleeps (NFR-R1)."),
        ("Web & Mobile Distribution: ", "The RBAC-gated Flutter Web Expert/Admin Portal deploys automatically as static assets on Vercel / Cloudflare Pages (zero server cost); the Flutter mobile app builds signed Android APK/AAB and iOS IPA artifacts via GitHub Actions."),
        ("Unified Database, Storage & Scheduler: ", "Supabase Free/Pro Tier hosts PostgreSQL 15+, pgvector (HNSW), GoTrue Authentication, private Storage buckets (expert licenses & offline ML matrices), and pg_cron (15-minute 24h SLA fallback job)."),
        ("Caching & Secrets Management: ", "Upstash Redis Serverless caches daily plans (24h TTL) within the 10,000 commands/day free tier. All API keys, Supabase service roles, and sandbox payment secrets are stored exclusively in environment variables (never committed to Git)."),
        ("CI/CD & Branching Strategy: ", "GitHub repository humraah-fyp enforces protected main branch rules: every US-xx feature branch must pass PyTest, Flutter Test, and Docker build verification on GitHub Actions before peer-approved merge."),
    ]
    insert_after_seq(h_dep, [make_label_body_p(l, b, bullet=True) for l, b in dep_items])

    # ------------------------------------------------------------------
    # 16. SECTION 12: FUTURE ENHANCEMENTS
    # ------------------------------------------------------------------
    h_fut = find_heading_para(body, "Future Enhancements")
    remove_following_template_paras(h_fut, ("Revised Project Plan",))
    fut_items = [
        ("1. Live JazzCash / EasyPaisa / Raast Production Merchant Integration: ", "Transition PaymentGatewayInterface from sandbox/mock webhooks to live merchant settlement once SECP entity registration and NTN onboarding are completed post-FYP."),
        ("2. Vendor Self-Service Portal & Automated Menu Sync: ", "Allow verified Pakistani tiffin services and restaurants to update daily menus, live PKR prices, and availability directly rather than relying on periodic manual curation (mitigating Risk R-05)."),
        ("3. Urdu Voice-Guided Coaching & Conversational Check-In: ", "Add Urdu speech-to-text / text-to-speech habit prompts and conversational evening check-ins for users with lower digital literacy."),
        ("4. Clinical Lab Report OCR & CGM Integration: ", "Allow users and nutritionists to upload blood panel PDFs (e.g., HbA1c, hemoglobin, vitamin D) for structured biomarker extraction into constraint_profiles."),
        ("5. Longitudinal Progressive Overload & Multi-Week Periodization: ", "Extend single-day workout planning into 4-to-12-week progressive overload mesocycles tracked against wearable recovery trends."),
    ]
    insert_after_seq(h_fut, [make_label_body_p(l, b, bullet=False) for l, b in fut_items])

    # ------------------------------------------------------------------
    # 17. SECTION 13: REVISED PROJECT PLAN
    # ------------------------------------------------------------------
    h_plan = find_heading_para(body, "Revised Project Plan")
    remove_following_template_paras(h_plan, ("References",))
    insert_after_seq(
        h_plan,
        [
            make_p_elem(
                "Humraah's 7-sprint (14-week active development, 78 total story points) schedule remains on track. Sprints 1 and 2 are complete (25 story points delivered, 53 points remaining). Adopting Flutter Web for the Expert/Admin Portal and Supabase pg_cron for the 24h SLA scheduler significantly de-risked Sprint 6 (21 story points) without extending the timeline.",
                align="both",
            ),
            build_new_table(
                ["Sprint", "Timeline", "User Stories", "Points", "Status", "Phase 2 Schedule Notes"],
                [
                    ["Sprint 1", "01/12–14/12/2026", "US-01, US-02", "7", "Completed", "Auth migrated to Supabase Auth + RLS; 8-constraint onboarding & Figma prototypes approved."],
                    ["Sprint 2", "Dec 2026–Jan 2027 (W6–W7)", "US-03, US-04", "18", "Completed", "Hybrid Diet Engine + pgvector ONNX substitution + Phase 2 SDS audit delivered."],
                    ["Sprint 3", "Jan–Feb 2027 (W8–W9)", "US-05", "8", "Next / In Progress", "AI Fitness Planning Engine + FitnessDB GIF integration & bodyweight fallback."],
                    ["Sprint 4", "Feb 2027 (W10–W11)", "US-06, US-07", "8", "Planned", "Mental Wellness Habit Engine + Evening Check-In + SVD nightly retraining hook."],
                    ["Sprint 5", "Feb 2027 (W12–W13)", "US-08", "5", "Planned", "Meal Discovery city filtering & WhatsApp/phone/delivery vendor redirection."],
                    ["Sprint 6", "Mar 2027 (W14–W15)", "US-09, US-11, US-13", "21", "Planned (De-risked)", "Shared Flutter Web Expert/Admin Portal + pg_cron 24h SLA fallback."],
                    ["Sprint 7", "Mar 2027 (W16–W17)", "US-10, US-12", "11", "Planned", "Health Connect/HealthKit sync, opt-in cycle-phase awareness, SUS & E2E QA."],
                ],
                [1100, 1600, 1500, 750, 1450, 3536],
                size_pt=9,
            ),
            make_image_para(doc, DIAGRAMS_DIR / "humraah_revised_gantt.png", width_in=6.35),
            make_caption_para("Figure 13.1 — Revised 7-Sprint Gantt Chart & 78-Point Burndown Tracker"),
        ],
    )

    # ------------------------------------------------------------------
    # 18. REFERENCES (IEEE Format)
    # ------------------------------------------------------------------
    h_ref = find_heading_para(body, "References")
    remove_following_template_paras(h_ref, ("Appendix A: Glossary",))
    refs = [
        "[1] World Health Organization (WHO), 'Healthy Diet Fact Sheet,' 2023. [Online]. Available: https://www.who.int/news-room/fact-sheets/detail/healthy-diet",
        "[2] A. Ali et al., 'Changes in food habits and motivation for healthy eating among Pakistani women,' Cambridge University Press, 2024.",
        "[3] T. C. Gheonea et al., 'Nutrition and Mental Well-Being: Exploring Connections and Holistic Approaches,' Journal of Clinical Medicine, vol. 12, no. 22, 2023.",
        "[4] F. Jacka et al., 'A randomized controlled trial of dietary improvement for adults with major depression,' BMC Medicine, 2017.",
        "[5] S. I. Soomro et al., 'Nutrient dataset development via FAO/INFOODS approach for infant nutritional survey in rural Matiari, Pakistan,' Food Chemistry, 2024.",
        "[6] Government of Pakistan / FAO, 'Food Composition Table for Pakistan, Revised 2001.' [Online]. Available: https://www.fao.org/fileadmin/templates/food_composition/documents/regional/Book_Food_Composition_Table_for_Pakistan_.pdf",
        "[7] Kashyap, 'Indian Recipes: Nutrition and Cooking Method Dataset,' Kaggle, 2026.",
        "[8] USDA Agricultural Research Service, 'FoodData Central,' Apr. 2024. [Online]. Available: https://fdc.nal.usda.gov",
        "[9] LeetCodeProfiles, 'FitnessDB — 1500+ Animated Exercises Dataset,' Kaggle, 2025.",
        "[10] A. Soundankar, 'Mental Health and Lifestyle Habits 2019–2024,' Kaggle, 2025.",
        "[11] ShenLab, 'MentalChat16K,' HuggingFace, 2025. [Online]. Available: https://huggingface.co/datasets/ShenLab/MentalChat16K",
        "[12] F. Ricci, L. Rokach, and B. Shapira, Recommender Systems Handbook, 2nd ed. Springer, 2015.",
        "[13] T. Chen and C. Guestrin, 'XGBoost: A Scalable Tree Boosting System,' in Proc. 22nd ACM SIGKDD Int. Conf. Knowledge Discovery and Data Mining, 2016, pp. 785–794.",
        "[14] N. Reimers and I. Gurevych, 'Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks,' in Proc. EMNLP-IJCNLP, 2019, pp. 3982–3992.",
        "[15] Y. A. Malkov and D. A. Yashunin, 'Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs,' IEEE Trans. Pattern Anal. Mach. Intell., vol. 42, no. 4, pp. 824–836, 2020.",
        "[16] Supabase Inc., 'Supabase Documentation: Auth, Row-Level Security, pgvector, and pg_cron,' 2026. [Online]. Available: https://supabase.com/docs",
        "[17] S. Ramirez, 'FastAPI Framework Documentation,' 2026. [Online]. Available: https://fastapi.tiangolo.com/",
        "[18] Google LLC, 'Flutter Documentation (Mobile & Web) & Android Health Connect API,' 2026. [Online]. Available: https://docs.flutter.dev/",
        "[19] Apple Inc., 'HealthKit Framework Documentation,' 2026. [Online]. Available: https://developer.apple.com/documentation/healthkit",
        "[20] Microsoft, 'ONNX Runtime: Cross-Platform High-Performance ML Inference,' 2026. [Online]. Available: https://onnxruntime.ai/",
        "[21] OWASP Foundation, 'OWASP API Security Top 10,' 2023. [Online]. Available: https://owasp.org/API-Security/",
        "[22] Government of Pakistan, 'Prevention of Electronic Crimes Act (PECA),' 2016.",
    ]
    insert_after_seq(h_ref, [make_p_elem(r, size_pt=10, space_before=30, space_after=40) for r in refs])

    # ------------------------------------------------------------------
    # 19. APPENDIX A: GLOSSARY
    # ------------------------------------------------------------------
    h_glo = find_heading_para(body, "Appendix A: Glossary")
    remove_following_template_paras(h_glo, ("Appendix B",))
    glossary_rows = [
        ["8 Constraint Dimensions", "Daily PKR budget, local ingredients, health conditions/allergies, halal preference, fitness level, equipment, routine type, and mood/energy state."],
        ["AI Pipeline", "Humraah's layered ML system: SQL hard-filter -> in-memory TF-IDF + SVD + XGBoost Ranker, plus on-demand ONNX + pgvector substitution."],
        ["asyncio.gather", "Python concurrent execution primitive running Diet, Fitness, and Mental Wellness engines in parallel with fault isolation (NFR-R5)."],
        ["Collaborative Filtering (SVD)", "Matrix factorization technique (Surprise SVD) uncovering latent user preferences once >= 7 days of check-in data exist."],
        ["Expert Portal", "RBAC-gated Flutter Web dashboard where verified nutritionists, physiotherapists, and psychologists review, modify, and approve premium plans."],
        ["FAO Pakistan FCT", "Food and Agriculture Organization Food Composition Table for Pakistan (2001) — foundational local nutritional reference."],
        ["FastAPI", "High-performance async Python web framework powering Humraah's REST API gateway and OpenAPI contracts."],
        ["FitnessDB", "Curated exercise dataset with 1,500+ animated GIF demonstrations used by the Fitness Planning Engine."],
        ["Flutter / Flutter Web", "Google's single-codebase Dart UI toolkit used for Humraah's iOS/Android mobile app and shared Expert/Admin web portal."],
        ["GoTrue (Supabase Auth)", "JWT-based authentication engine integrated natively with PostgreSQL Row-Level Security."],
        ["Halal", "Dietary compliance under Islamic law; enforced as a non-negotiable SQL hard-filter unless explicitly opted out."],
        ["Health Connect / HealthKit", "Official Android and Apple OS health aggregators queried optionally for steps, heart rate, sleep, and calories (US-10)."],
        ["HNSW Index", "Hierarchical Navigable Small World graph index used by pgvector for sub-25 ms approximate nearest-neighbor vector search."],
        ["Meal Discovery", "Vendor filtering and deep-link redirection (WhatsApp, phone, delivery apps) connecting users to local Pakistani tiffin services."],
        ["Modular Monolith", "Architectural style encapsulating isolated domain modules within one deployable FastAPI service to eliminate distributed latency."],
        ["ONNX Runtime", "Lightweight (~90 MB RAM) inference runtime executing quantized all-MiniLM-L6-v2 embeddings on free-tier containers."],
        ["PECA 2016", "Pakistan's Prevention of Electronic Crimes Act governing responsible digital health data handling."],
        ["pg_cron", "Native PostgreSQL job scheduler running every 15 minutes inside Supabase to auto-approve premium plans after the 24h SLA."],
        ["pgvector", "PostgreSQL extension enabling ACID relational filtering and 384-dim cosine similarity search in one query (supersedes Phase 1's separate Pinecone proposal)."],
        ["PKR", "Pakistani Rupee; currency unit for user budgets, recipe costs, and meal discovery pricing."],
        ["RAG", "Retrieval-Augmented Generation / retrieval-grounded substitution matching unavailable ingredients against FAO/USDA vectors."],
        ["RLS (Row-Level Security)", "PostgreSQL database-layer access policy restricting rows by authenticated auth.uid() and JWT role."],
        ["SDS", "Software Design Specification — this Phase 2 architectural and detailed design document."],
        ["SLA", "Service Level Agreement: <= 5s for free-tier plan generation (NFR-P1) and <= 24h for premium expert review (NFR-R3)."],
        ["Supabase", "Managed PostgreSQL platform bundling Auth, RLS, pgvector, Storage, and pg_cron."],
        ["TF-IDF", "Term Frequency–Inverse Document Frequency content similarity scoring over local recipes and ingredients."],
        ["Upstash Redis", "Serverless Redis cache storing daily plan JSON responses (24h TTL) to prevent redundant AI recomputation."],
        ["XGBoost Ranker", "Gradient-boosted tree model scoring candidate meals simultaneously across all 8 user constraint dimensions."],
    ]
    insert_after_seq(
        h_glo,
        [
            make_p_elem("Table A.1 defines all domain, architectural, and Scrum terms referenced throughout this Phase 2 SDS.", align="both"),
            build_new_table(["Term / Acronym", "Definition"], glossary_rows, [2600, 7336], size_pt=9),
        ],
    )

    # ------------------------------------------------------------------
    # 20. APPENDIX B: SPRINT 2 RETROSPECTIVE & CLEANUP OF ROBOCART EXAMPLE
    # ------------------------------------------------------------------
    # Advisor name on p[162] (right above bottom-bordered p[162] or inside p[162])
    set_para_text_preserve_format(items[162], "Dr. Rabia Tehseen", size_pt=11)

    # Appendix B tables: [168], [171], [175], [178], [181], [184], [189]
    populate_existing_table(
        items[168],
        [
            ["Team Name / Project Name", "Team Humraah (Group F26CS018) — Humraah: An AI-Driven Personalised Wellness Platform"],
            ["Phase", "Phase 2 (System Design & Architecture)"],
            ["Sprint / Cycle Number", "Sprint 2 (Dec 2026 – Jan 2027: Phase 2 SDS & AI Diet Engine)"],
            ["Date", "14/12/2026"],
            ["Facilitator", "Javaria Amir (Rotated from Minal Abid in Sprint 1)"],
            ["Attendees", "Minal Abid (L1F23BSCS0160), Javaria Amir (L1F23BSCS0178), Syeda Aroha Zainab (L1F23BSCS1229)"],
            ["Supervisor Present", "Yes (Dr. Rabia Tehseen — Review Sign-Off)"],
        ],
        keep_header_rows=0,
        size_pt=10,
    )
    # Re-bold col 0 of header key-value table [168]
    for tr in items[168].findall(qn("w:tr")):
        tcs = tr.findall(qn("w:tc"))
        txt0 = "".join(t.text or "" for t in tcs[0].findall(f".//{qn('w:t')}")).strip()
        set_cell_text(tcs[0], txt0, bold=True, size_pt=10)

    populate_existing_table(
        items[171],
        [
            ["Epic", "EP-02", "AI Diet Planning Engine (Content-based + Collaborative + XGBoost PKR costing)", "Achieved", ""],
            ["User Story", "US-03", "Generate full breakfast-to-dinner Pakistani diet plan <= 5s with recipes & macros", "Achieved", ""],
            ["User Story", "US-04", "Ingredient substitution via semantic vector search & pantry matching", "Achieved", ""],
            ["Architecture / Design", "ARCH-02", "Phase 2 Tech Stack Audit: Firebase+Pinecone -> Supabase RLS+pgvector; ONNX+asyncio", "Achieved", ""],
            ["UML & Schema", "DOC-UML-02", "PlantUML UML suite (Use Case, Class, 2x Sequence, Activity), Chen ERD, 14-table Relational Schema & 20 API contracts", "Achieved", ""],
            ["Testing / QA", "TEST-02", "PyTest unit/pgvector suite + 50-concurrent-user Locust/FastAPI load benchmark in staging", "Partially Achieved", "Local PyTest & p95 timing passed (2.1s); formal 50-user Render staging load run deferred to Sprint 3 startup."],
        ],
        size_pt=9,
    )

    populate_existing_table(
        items[175],
        [
            ["TEST-02-LOAD", "Execute 50-concurrent-user load test on Dockerized Render staging container (NFR-P4)", "Sprint 3 (Week 1)", "Unit and local FastAPI benchmarks passed; remote container cold-start keep-alive verification scheduled at Sprint 3 kickoff."],
        ],
        size_pt=9,
    )

    populate_existing_table(
        items[178],
        [
            ["1", "Set up Trello board with all 13 user stories and Sprint 2 cards active", "Minal Abid", "Done", "Board shared with Dr. Rabia Tehseen; all Sprint 2 cards tracked through In Review -> Done."],
            ["2", "Apply 11 SRS revision items identified in peer review", "Minal Abid", "Done", "All 11 SRS revisions integrated into Phase 1 v1.1 sign-off."],
            ["3", "Confirm Sprint 2 story assignments with groupmates", "Javaria Amir", "Done", "US-03/US-04 split cleanly across dataset curation, XGBoost ranking, and pgvector API."],
        ],
        size_pt=9,
    )

    populate_existing_table(
        items[181],
        [
            ["Start doing", "• Start running GitHub Actions PyTest + schema migration checks on every feature/US-xx Pull Request before peer review.\n• Start maintaining a shared seed_data.sql script whenever new Pakistani recipes or ingredients are curated."],
            ["Stop doing", "• Stop testing ML models only inside Google Colab notebooks without exporting ONNX artifacts and checking container RAM footprint (< 512 MB).\n• Stop coupling external SaaS vendors (Firebase + Pinecone) when PostgreSQL extensions already satisfy the requirement atomically."],
            ["Continue doing", "• Continue rotating sprint retrospective facilitation across all three team members.\n• Continue bi-weekly supervisor design reviews with Dr. Rabia Tehseen to validate clinical safety and PKR budget accuracy."],
        ],
        size_pt=9,
    )

    populate_existing_table(
        items[184],
        [
            ["1", "Run 50-concurrent-user staging benchmark on Dockerized FastAPI + Render keep-alive ping", "Minal Abid", "Sprint 3 Day 3", "TEST-02-LOAD / NFR-P4", "Open"],
            ["2", "Finalize FitnessDB GIF asset caching & bodyweight fallback unit tests", "Syeda Aroha Zainab", "Sprint 3 End", "US-05 / EP-03", "Open"],
            ["3", "Prepare curated Pakistani recipe & ingredient pgvector seed dataset (>= 300 dishes)", "Javaria Amir", "Sprint 3 Mid", "Risk R-01 / EP-02", "Open"],
        ],
        size_pt=9,
    )

    populate_existing_table(
        items[189],
        [
            ["18", "18", "0", "2 (Resolved: PyTorch OOM & FAO 2001 FCT size)", "Delivered US-03 & US-04 (18 pts) + Phase 2 architectural consolidation; staging load check carried as minor QA task."],
        ],
        size_pt=9,
    )

    # Remove RoboCart Worked Example cached entries from TOC SDT (outer fldChar end is on empty SDT[38])
    for sdt in body.findall(qn("w:sdt")):
        for p_el in list(sdt.findall(f".//{qn('w:p')}")):
            ptxt = "".join(t.text or "" for t in p_el.findall(f".//{qn('w:t')}"))
            if "Worked Example" in ptxt or "RoboCart" in ptxt:
                p_el.getparent().remove(p_el)

    # Remove Appendix B template instructional helper paragraphs
    app_b_helpers = (
        "List every item planned for the sprint",
        "Add as many rows as needed per type",
        "List only the items marked Not Achieved",
        "Leave this table empty only for your very first",
        "Aim for two to four honest, specific points",
        "Keep this list short.",
        "A quick, honest snapshot of the sprint's numbers.",
    )
    for p_el in list(body):
        if p_el.tag == qn("w:p"):
            ptxt = "".join(t.text or "" for t in p_el.findall(f".//{qn('w:t')}")).strip()
            if any(ptxt.startswith(h) for h in app_b_helpers):
                p_el.getparent().remove(p_el)

    # Remove RoboCart Worked Example pages ONLY ([191]..[208]), NEVER touching [209] (landscape sectPr) or [210] (Meeting Report)!
    body_children = list(body)
    start_del_idx = None
    end_del_idx = None
    for idx, ch in enumerate(body_children):
        if ch.tag == qn("w:p"):
            txt = "".join(t.text or "" for t in ch.findall(f".//{qn('w:t')}")).strip()
            if "Worked Example (For Reference Only)" in txt:
                # Include the page-break paragraph immediately before it if present
                prev = body_children[idx - 1]
                if prev.tag == qn("w:p") and any(b.get(qn("w:type")) == "page" for b in prev.findall(f".//{qn('w:br')}")):
                    start_del_idx = idx - 1
                else:
                    start_del_idx = idx
        # Stop right BEFORE the paragraph carrying the landscape sectPr before the Meeting Report table
        if ch.tag == qn("w:p") and ch.find(f"{qn('w:pPr')}/{qn('w:sectPr')}") is not None:
            # Check if next element is the Semester wise SDP Meeting Report table
            if idx + 1 < len(body_children) and body_children[idx + 1].tag == qn("w:tbl"):
                t_txt = "".join(t.text or "" for t in body_children[idx + 1].findall(f".//{qn('w:t')}"))
                if "Semester wise SDP Meeting Report" in t_txt:
                    end_del_idx = idx  # exclusive: do NOT delete idx!
                    break

    if start_del_idx is None or end_del_idx is None or start_del_idx >= end_del_idx:
        raise RuntimeError(f"Could not safely locate RoboCart cleanup bounds: start={start_del_idx}, end={end_del_idx}")

    for ch in body_children[start_del_idx:end_del_idx]:
        ch.getparent().remove(ch)

    # ------------------------------------------------------------------
    # 21. FINAL PCIT SEMESTER WISE SDP MEETING REPORT TABLE
    # ------------------------------------------------------------------
    meeting_tbl = None
    for ch in body:
        if ch.tag == qn("w:tbl"):
            txt = "".join(t.text or "" for t in ch.findall(f".//{qn('w:t')}"))
            if "Semester wise SDP Meeting Report" in txt:
                meeting_tbl = ch
                break
    if meeting_tbl is None:
        raise RuntimeError("Semester wise SDP Meeting Report table not found!")

    m_rows = meeting_tbl.findall(qn("w:tr"))
    # Row 3: Group ID (tc[1]), Roll# 1 (tc[2]), Name 1 (tc[3]), Advisor (tc[4])
    r3_tcs = m_rows[3].findall(qn("w:tc"))
    set_cell_text(r3_tcs[1], "F26CS018", bold=True, size_pt=10)
    set_cell_text(r3_tcs[2], "L1F23BSCS0160", bold=False, size_pt=10)
    set_cell_text(r3_tcs[3], "Minal Abid", bold=False, size_pt=10)
    set_cell_text(r3_tcs[4], "Dr. Rabia Tehseen", bold=False, size_pt=10)

    # Row 4: Roll# 2 (tc[2]), Name 2 (tc[3])
    r4_tcs = m_rows[4].findall(qn("w:tc"))
    set_cell_text(r4_tcs[2], "L1F23BSCS0178", bold=False, size_pt=10)
    set_cell_text(r4_tcs[3], "Javaria Amir", bold=False, size_pt=10)

    # Row 5: Roll# 3 (tc[2]), Name 3 (tc[3])
    r5_tcs = m_rows[5].findall(qn("w:tc"))
    set_cell_text(r5_tcs[2], "L1F23BSCS1229", bold=False, size_pt=10)
    set_cell_text(r5_tcs[3], "Syeda Aroha Zainab", bold=False, size_pt=10)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUTPUT_PATH))
    print(f"Successfully generated: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
