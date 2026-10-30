import sys
import os
import pptx
from pptx.util import Pt
from pptx.oxml import parse_xml

# Configure UTF-8
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass


def apply_tnr_to_paragraph(p):
    p.font.name = "Times New Roman"
    ns = 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
    
    # Update pPr default run props if present
    pPr = p._p.get_or_add_pPr()
    defRPr = pPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}defRPr")
    if defRPr is not None:
        for tag in ["latin", "ea", "cs"]:
            node = defRPr.find(f"{{http://schemas.openxmlformats.org/drawingml/2006/main}}{tag}")
            if node is None:
                defRPr.append(parse_xml(f'<a:{tag} {ns} typeface="Times New Roman"/>'))
            else:
                node.set("typeface", "Times New Roman")

    for r in p.runs:
        r.font.name = "Times New Roman"
        rPr = r._r.get_or_add_rPr()
        for tag in ["latin", "ea", "cs"]:
            node = rPr.find(f"{{http://schemas.openxmlformats.org/drawingml/2006/main}}{tag}")
            if node is None:
                rPr.append(parse_xml(f'<a:{tag} {ns} typeface="Times New Roman"/>'))
            else:
                node.set("typeface", "Times New Roman")


def apply_tnr_to_text_frame(tf):
    for p in tf.paragraphs:
        apply_tnr_to_paragraph(p)


def apply_font_to_presentation(pptx_path):
    print(f"Applying Times New Roman to: {pptx_path}")
    prs = pptx.Presentation(pptx_path)

    for s_idx, slide in enumerate(prs.slides):
        print(f"Processing Slide {s_idx + 1}...")
        for sh_idx, shape in enumerate(slide.shapes):
            if shape.has_text_frame:
                apply_tnr_to_text_frame(shape.text_frame)
            elif shape.has_table:
                for row in shape.table.rows:
                    for cell in row.cells:
                        apply_tnr_to_text_frame(cell.text_frame)
            elif shape.has_chart:
                chart = shape.chart
                if chart.has_title and chart.chart_title.has_text_frame:
                    apply_tnr_to_text_frame(chart.chart_title.text_frame)

    prs.save(pptx_path)
    print(f"Saved successfully: {pptx_path}")


if __name__ == "__main__":
    local_path = r"F:\ANTIGRAVITY PROJECT\39. BAO CAO TUAN THANG TO CHUYEN MON\SKILL BAO CAO THANG\THANG 10\BAO CAO THANG 10 2026 - GALA.pptx"
    network_path = r"\\10.4.4.14\Chi nhanh BD Noi that\CN Noi That\04. Engineering - Planning Div\17. TO GALLEY LAVATORY\02. BAO CAO\02. BAO CAO THANG\2026\THANG 10\BAO CAO THANG 10 2026 - GALA.pptx"
    network_can_chinh = r"\\10.4.4.14\Chi nhanh BD Noi that\CN Noi That\04. Engineering - Planning Div\17. TO GALLEY LAVATORY\02. BAO CAO\02. BAO CAO THANG\2026\THANG 10\BAO CAO THANG 10 2026 - GALA (Can chinh).pptx"

    # 1. Update local
    apply_font_to_presentation(local_path)

    # 2. Update network files
    import shutil
    for net_f in [network_path, network_can_chinh]:
        try:
            shutil.copy2(local_path, net_f)
            print(f"Updated network file: {net_f}")
        except PermissionError:
            print(f"Network file currently open: {net_f}. Trying direct save...")
            try:
                apply_font_to_presentation(net_f)
            except Exception as e:
                print(f"Could not overwrite {net_f}: {e}")
