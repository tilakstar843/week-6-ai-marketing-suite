import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    """Sets background color of a table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    """Sets padding for a table cell in twentieths of a point (dxa)."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_heading_with_color(doc, text, level, space_before=12, space_after=6):
    """Adds a heading with styling and spacing."""
    heading = doc.add_heading(text, level=level)
    heading.paragraph_format.space_before = Pt(space_before)
    heading.paragraph_format.space_after = Pt(space_after)
    heading.paragraph_format.keep_with_next = True
    
    # Style fonts
    for run in heading.runs:
        run.font.name = 'Arial'
        if level == 1:
            run.font.size = Pt(18)
            run.font.color.rgb = RGBColor(30, 22, 16) # Espresso Slate
            run.bold = True
        elif level == 2:
            run.font.size = Pt(14)
            run.font.color.rgb = RGBColor(45, 106, 79) # Aero Emerald
            run.bold = True
        else:
            run.font.size = Pt(12)
            run.font.color.rgb = RGBColor(100, 100, 100)
            run.bold = True
    return heading

def add_styled_paragraph(doc, text, space_after=6, bold=False, italic=False, color=None):
    """Adds a paragraph with standard body text styling."""
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = 'Arial'
    run.font.size = Pt(11)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = color
    return p

def add_callout_box(doc, text, title="IMPORTANT STEP"):
    """Adds a styled callout box (represented as a 1x1 table) for placeholders."""
    table = doc.add_table(rows=1, cols=1)
    table.alignment = docx.enum.table.WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    set_cell_background(cell, "F4EFEA") # Warm Oat background
    set_cell_margins(cell, top=180, bottom=180, left=250, right=250)
    
    # Border styling (thin left border)
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="2D6A4F"/>' # Thick green left border
        f'<w:bottom w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)
    
    # Add content to callout
    p1 = cell.paragraphs[0]
    p1.paragraph_format.space_after = Pt(4)
    r_title = p1.add_run(f"⚠️ {title}\n")
    r_title.font.name = 'Arial'
    r_title.font.size = Pt(11)
    r_title.bold = True
    r_title.font.color.rgb = RGBColor(45, 106, 79)
    
    r_text = p1.add_run(text)
    r_text.font.name = 'Arial'
    r_text.font.size = Pt(10)
    r_text.italic = True
    r_text.font.color.rgb = RGBColor(80, 80, 80)
    
    doc.add_paragraph().paragraph_format.space_after = Pt(6) # Spacing after table

def build_docx(brand_bible_text, marketing_content, filename):
    """
    Builds and saves the formatted Word document report.
    """
    doc = docx.Document()
    
    # Page setup
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
        
    # --- Title Page Header ---
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_p.paragraph_format.space_before = Pt(36)
    title_p.paragraph_format.space_after = Pt(6)
    
    title_run = title_p.add_run("AI CREATORS ARENA 2026\n")
    title_run.font.name = 'Arial'
    title_run.font.size = Pt(14)
    title_run.bold = True
    title_run.font.color.rgb = RGBColor(45, 106, 79)
    
    subtitle_run = title_p.add_run("Week 6 Project Submission: AI Marketing Engine\n")
    subtitle_run.font.name = 'Arial'
    subtitle_run.font.size = Pt(22)
    subtitle_run.bold = True
    subtitle_run.font.color.rgb = RGBColor(30, 22, 16)
    
    info_p = doc.add_paragraph()
    info_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    info_p.paragraph_format.space_after = Pt(24)
    info_run = info_p.add_run("Single Source of Truth, Bot screenshots & Weekly Content Pack")
    info_run.font.name = 'Arial'
    info_run.font.size = Pt(11)
    info_run.italic = True
    info_run.font.color.rgb = RGBColor(100, 100, 100)
    
    doc.add_page_break()
    
    # --- Section 1: Brand Bible ---
    add_heading_with_color(doc, "Section 1: Brand Bible", level=1)
    add_styled_paragraph(doc, "This section contains the company's definitive Brand Bible. It serves as our 'Single Source of Truth' to align all marketing, copy, design, and customer interactions.", italic=True)
    
    # Parse and add Brand Bible paragraphs
    # Simple line-by-line markdown parser for headings and list items
    lines = brand_bible_text.split('\n')
    for line in lines:
        line_strip = line.strip()
        if not line_strip:
            continue
            
        if line_strip.startswith("###") or line_strip.startswith("##") or line_strip.startswith("#"):
            title_text = line_strip.lstrip("#").strip()
            # Determine level
            level = 2
            if line_strip.startswith("# "):
                level = 1
            elif line_strip.startswith("## "):
                level = 2
            else:
                level = 3
            add_heading_with_color(doc, title_text, level=level)
        elif line_strip.startswith("* ") or line_strip.startswith("- "):
            # Bullet point
            p = doc.add_paragraph(style='List Bullet')
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.15
            bullet_text = line_strip[2:]
            
            # Simple bold parsing (e.g. **Bold**: normal)
            if "**" in bullet_text:
                parts = bullet_text.split("**")
                # Parts alternate: normal, bold, normal...
                for idx, part in enumerate(parts):
                    if not part:
                        continue
                    run = p.add_run(part)
                    run.font.name = 'Arial'
                    run.font.size = Pt(11)
                    if idx % 2 == 1:
                        run.bold = True
            else:
                run = p.add_run(bullet_text)
                run.font.name = 'Arial'
                run.font.size = Pt(11)
        else:
            add_styled_paragraph(doc, line_strip)
            
    doc.add_page_break()
    
    # --- Section 2: Telegram Bot Screenshot ---
    add_heading_with_color(doc, "Section 2: Telegram Bot Integration", level=1)
    add_styled_paragraph(doc, "Here is the visual documentation of the Telegram Business Assistant bot interacting with customers, demonstrating checkout logic and redirection to WhatsApp.", italic=True)
    
    add_callout_box(
        doc,
        "Please take a screenshot of your active Telegram Bot (e.g. on your phone or Telegram Web) showing your conversations and order flows. Right-click here and paste (or drag and drop) the screenshot directly into this box.",
        title="PASTE TELEGRAM BOT SCREENSHOT HERE"
    )
    
    add_styled_paragraph(doc, "Bot Username: @" + marketing_content.get("telegram_bot_username", "aerobeans_cmo_bot"), bold=True)
    add_styled_paragraph(doc, "Redirect Link: https://wa.me/" + marketing_content.get("whatsapp_number", "919876543210"), italic=True)
    
    doc.add_page_break()
    
    # --- Section 3: Automated Marketing Content Pack ---
    add_heading_with_color(doc, "Section 3: Automated Content Marketing Pack", level=1)
    add_styled_paragraph(doc, "The following weekly SEO content, blog article, and social media posts were programmatically generated by our AI CMO agent and logged into Google Sheets.", italic=True)
    
    # Content block
    add_heading_with_color(doc, "SEO Metadata & Target Keywords", level=2)
    
    table = doc.add_table(rows=3, cols=2)
    table.alignment = docx.enum.table.WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    # Set widths
    table.columns[0].width = Inches(2.0)
    table.columns[1].width = Inches(4.5)
    
    headers = ["Field / Metric", "Generated Content Value"]
    values = [
        ("Target Keyword", marketing_content.get("keyword", "")),
        ("SEO Meta Title", marketing_content.get("meta_title", "")),
        ("SEO Meta Description", marketing_content.get("meta_description", ""))
    ]
    
    # Set headers
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = headers[0]
    hdr_cells[1].text = headers[1]
    for cell in hdr_cells:
        set_cell_background(cell, "2D6A4F") # Green
        set_cell_margins(cell, top=120, bottom=120, left=150, right=150)
        cell.paragraphs[0].runs[0].font.name = 'Arial'
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        
    # Set values
    for row_idx, (field, val) in enumerate(values):
        row_cells = table.rows[row_idx].cells if row_idx == 0 else table.add_row().cells
        row_cells[0].text = field
        row_cells[1].text = val
        for c_idx, cell in enumerate(row_cells):
            set_cell_margins(cell, top=100, bottom=100, left=150, right=150)
            if row_idx % 2 == 1:
                set_cell_background(cell, "F4EFEA") # Zebra styling
            cell.paragraphs[0].runs[0].font.name = 'Arial'
            cell.paragraphs[0].runs[0].font.size = Pt(10)
            if c_idx == 0:
                cell.paragraphs[0].runs[0].font.bold = True
                
    doc.add_paragraph().paragraph_format.space_after = Pt(12)
    
    # Blog post
    add_heading_with_color(doc, "Weekly SEO Blog Article", level=2)
    blog_lines = marketing_content.get("blog", "").split("\n")
    for b_line in blog_lines:
        b_line_strip = b_line.strip()
        if not b_line_strip:
            continue
        if b_line_strip.startswith("## ") or b_line_strip.startswith("# "):
            title = b_line_strip.lstrip("#").strip()
            add_heading_with_color(doc, title, level=3)
        elif b_line_strip.startswith("1. ") or b_line_strip.startswith("2. ") or b_line_strip.startswith("3. "):
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.15
            run = p.add_run(b_line_strip)
            run.font.name = 'Arial'
            run.font.size = Pt(11)
        else:
            add_styled_paragraph(doc, b_line_strip)
            
    doc.add_paragraph().paragraph_format.space_after = Pt(12)
    
    # Social Posts
    add_heading_with_color(doc, "Social Media Post Pack", level=2)
    
    add_heading_with_color(doc, "Instagram Caption", level=3)
    p_ig = doc.add_paragraph()
    p_ig.paragraph_format.space_after = Pt(12)
    p_ig.paragraph_format.line_spacing = 1.15
    run_ig = p_ig.add_run(marketing_content.get("instagram_caption", ""))
    run_ig.font.name = 'Arial'
    run_ig.font.size = Pt(10.5)
    run_ig.italic = True
    
    add_heading_with_color(doc, "LinkedIn Professional Post", level=3)
    p_li = doc.add_paragraph()
    p_li.paragraph_format.space_after = Pt(12)
    p_li.paragraph_format.line_spacing = 1.15
    run_li = p_li.add_run(marketing_content.get("linkedin_post", ""))
    run_li.font.name = 'Arial'
    run_li.font.size = Pt(10.5)
    
    # --- Section 4: Product Asset Placeholders ---
    doc.add_page_break()
    add_heading_with_color(doc, "Section 4: Visual Marketing Assets", level=1)
    add_styled_paragraph(doc, "This section references the product photo and promotional video assets generated for this brand.", italic=True)
    
    add_callout_box(
        doc,
        "Please insert the Product Photo captured (or generated using Manus.im) inside this space.",
        title="PASTE PRODUCT PHOTO HERE"
    )
    
    add_callout_box(
        doc,
        "Please insert the screenshot/link of your Promotional Video generated using PixVerse.ai here.",
        title="PASTE PROMOTIONAL VIDEO PLACEHOLDER HERE"
    )
    
    # Save document
    doc.save(filename)
    print(f"Word document saved to {filename}")

if __name__ == "__main__":
    from run_cmo_agent import generate_brand_bible, generate_marketing_content
    from config import BUSINESS_PROFILE
    
    bible = generate_brand_bible()
    content = generate_marketing_content()
    # Add profile items
    content["whatsapp_number"] = BUSINESS_PROFILE["whatsapp_number"]
    content["telegram_bot_username"] = BUSINESS_PROFILE["telegram_bot_username"]
    
    output_path = os.path.join(r"c:\Users\Tilak_2\OneDrive\Desktop\week 6-nxtwave", "AI_Creators_Arena_Week_6_Submission.docx")
    build_docx(bible, content, output_path)
