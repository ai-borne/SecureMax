"""Minimal Markdown -> .docx writer (standard library only), for the constructs the lessons use:
headings, paragraphs, bold/italic/code, bullets, numbered lines, tables, block quotes, rules."""
import re
import zipfile
from xml.sax.saxutils import escape

W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
INLINE = re.compile(r"\*\*(.+?)\*\*|\*(?!\s)(.+?)(?<!\s)\*|`([^`]+)`")


def runs(text, bold=False, italic=False):
    def run(t, b, i, code=False):
        if not t:
            return ""
        pr = ("<w:b/>" if b else "") + ("<w:i/>" if i else "") + ('<w:rFonts w:ascii="Courier New" w:hAnsi="Courier New"/>' if code else "")
        return f'<w:r><w:rPr>{pr}</w:rPr><w:t xml:space="preserve">{escape(t)}</w:t></w:r>'
    out, pos = "", 0
    for m in INLINE.finditer(text):
        out += run(text[pos:m.start()], bold, italic)
        if m.group(1) is not None:
            out += runs(m.group(1), True, italic)
        elif m.group(2) is not None:
            out += runs(m.group(2), bold, True)
        else:
            out += run(m.group(3), bold, italic, True)
        pos = m.end()
    return out + run(text[pos:], bold, italic)


def para(text, style=None, level=None, indent=0, bold=False):
    pr = f'<w:pStyle w:val="{style}"/>' if style else ""
    if level is not None:
        pr += f'<w:numPr><w:ilvl w:val="{level}"/><w:numId w:val="1"/></w:numPr>'
    elif indent:
        pr += f'<w:ind w:left="{indent}"/>'
    return f"<w:p><w:pPr>{pr}</w:pPr>{runs(text, bold)}</w:p>"


def table(rows):
    cells = [[c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", r.strip().strip("|"))] for r in rows]
    cells = [r for r in cells if not (any(r) and all(re.fullmatch(r":?-+:?", c) for c in r if c))]
    cols = max(len(r) for r in cells)
    widest = [max(len(r[i]) if i < len(r) else 0 for r in cells) for i in range(cols)]
    share = [max(min(w, 60), 5) for w in widest]
    widths = [int(9600 * s / sum(share)) for s in share]
    edges = "".join(f'<w:{e} w:val="single" w:sz="4" w:color="999999"/>' for e in ("top", "left", "bottom", "right", "insideH", "insideV"))
    xml = f'<w:tbl><w:tblPr><w:tblW w:w="9600" w:type="dxa"/><w:tblBorders>{edges}</w:tblBorders></w:tblPr><w:tblGrid>'
    xml += "".join(f'<w:gridCol w:w="{w}"/>' for w in widths) + "</w:tblGrid>"
    for n, row in enumerate(cells):
        xml += "<w:tr>" + ("<w:trPr><w:tblHeader/></w:trPr>" if n == 0 else "")
        for i in range(cols):
            xml += f'<w:tc><w:tcPr><w:tcW w:w="{widths[i]}" w:type="dxa"/></w:tcPr>{para(row[i] if i < len(row) else "", bold=n == 0)}</w:tc>'
        xml += "</w:tr>"
    return xml + "</w:tbl>"


def body(md):
    out, rows = [], []
    for line in md.split("\n") + [""]:
        if line.lstrip().startswith("|"):
            rows.append(line)
            continue
        if rows:
            out.append(table(rows) + para(""))
            rows = []
        s = line.strip()
        pad = len(line) - len(line.lstrip())
        if not s:
            continue
        if m := re.match(r"(#{1,4}) (.*)", s):
            out.append(para(m.group(2), f"Heading{len(m.group(1))}"))
        elif s in ("---", "***"):
            out.append('<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="6" w:color="999999"/></w:pBdr></w:pPr></w:p>')
        elif m := re.match(r"[-*] (.*)", s):
            out.append(para(m.group(1), level=min(pad // 2, 2)))
        elif s.startswith(">"):
            out.append(para(s.lstrip("> "), indent=567))
        else:
            out.append(para(s, indent=360 * min(pad // 2, 3)))
    return "".join(out)


def _styles():
    sizes = {1: 34, 2: 28, 3: 24, 4: 22}
    xml = f'<w:styles {W}><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:sz w:val="21"/></w:rPr></w:rPrDefault>'
    xml += '<w:pPrDefault><w:pPr><w:spacing w:after="100"/></w:pPr></w:pPrDefault></w:docDefaults>'
    for n, size in sizes.items():
        xml += (f'<w:style w:type="paragraph" w:styleId="Heading{n}"><w:name w:val="heading {n}"/>'
                f'<w:pPr><w:keepNext/><w:spacing w:before="220" w:after="120"/><w:outlineLvl w:val="{n - 1}"/></w:pPr>'
                f'<w:rPr><w:b/><w:sz w:val="{size}"/></w:rPr></w:style>')
    return xml + "</w:styles>"


def _numbering():
    levels = "".join(f'<w:lvl w:ilvl="{i}"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="•"/>'
                     f'<w:pPr><w:ind w:left="{720 * (i + 1)}" w:hanging="360"/></w:pPr></w:lvl>' for i in range(3))
    return (f'<w:numbering {W}><w:abstractNum w:abstractNumId="0">{levels}</w:abstractNum>'
            '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>')


def write_docx(md, dest):
    ct = "application/vnd.openxmlformats-officedocument.wordprocessingml"
    rel = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    parts = {
        "[Content_Types].xml": '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        f'<Override PartName="/word/document.xml" ContentType="{ct}.document.main+xml"/>'
        f'<Override PartName="/word/styles.xml" ContentType="{ct}.styles+xml"/>'
        f'<Override PartName="/word/numbering.xml" ContentType="{ct}.numbering+xml"/></Types>',
        "_rels/.rels": '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        f'<Relationship Id="rId1" Type="{rel}/officeDocument" Target="word/document.xml"/></Relationships>',
        "word/_rels/document.xml.rels": '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        f'<Relationship Id="rId1" Type="{rel}/styles" Target="styles.xml"/>'
        f'<Relationship Id="rId2" Type="{rel}/numbering" Target="numbering.xml"/></Relationships>',
        "word/styles.xml": _styles(),
        "word/numbering.xml": _numbering(),
        "word/document.xml": f'<w:document {W}><w:body>{body(md)}<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
        '<w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134"/></w:sectPr></w:body></w:document>',
    }
    dest.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for name, xml in parts.items():
            z.writestr(name, '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>' + xml)
