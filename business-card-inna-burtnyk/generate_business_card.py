from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parent
QR_PATH = Path("/Users/mariiaburtnyk/Downloads/innaburtnyk_ph_qr.png")

TRIM_W_MM = 90
TRIM_H_MM = 50
BLEED_MM = 3
PAGE_W_MM = TRIM_W_MM + BLEED_MM * 2
PAGE_H_MM = TRIM_H_MM + BLEED_MM * 2
SAFE_MM = 7

PDF_PATH = ROOT / "inna-burtnyk-business-card-print-90x50mm-bleed.pdf"
FRONT_PNG = ROOT / "inna-burtnyk-business-card-front-preview.png"
BACK_PNG = ROOT / "inna-burtnyk-business-card-back-preview.png"

INK = "#261B18"
BURGUNDY = "#611118"
ESPRESSO = "#574841"
CREAM = "#F5E8D3"
CHAMPAGNE = "#D9C49B"
MUTED = "#BFAF9A"

MM_TO_PT = 72 / 25.4
PNG_DPI = 300
PX_PER_MM = PNG_DPI / 25.4


def mm(value):
    return value * MM_TO_PT


def px(value):
    return round(value * PX_PER_MM)


def register_fonts():
    fonts = {
        "DidotCustom": "/System/Library/Fonts/Supplemental/Didot.ttc",
        "AvenirCustom": "/System/Library/Fonts/Avenir.ttc",
        "HelveticaNeueCustom": "/System/Library/Fonts/HelveticaNeue.ttc",
    }
    for name, path in fonts.items():
        try:
            pdfmetrics.registerFont(TTFont(name, path))
        except Exception:
            pass


def pil_font(path, size):
    try:
        return ImageFont.truetype(path, size=size)
    except Exception:
        return ImageFont.load_default()


def draw_spaced_pdf(c, text, x_center, y, font_name, font_size, char_space, color):
    text_obj = c.beginText()
    text_obj.setTextOrigin(x_center, y)
    text_obj.setFont(font_name, font_size)
    text_obj.setFillColor(HexColor(color))
    text_obj.setCharSpace(char_space)
    width = c.stringWidth(text, font_name, font_size) + max(0, len(text) - 1) * char_space
    text_obj.setTextOrigin(x_center - width / 2, y)
    text_obj.textLine(text)
    c.drawText(text_obj)


def draw_trim_guides_pdf(c):
    c.saveState()
    c.setStrokeColor(HexColor("#FFFFFF"))
    c.setLineWidth(mm(0.12))
    c.setDash(1, 2)
    c.rect(mm(BLEED_MM), mm(BLEED_MM), mm(TRIM_W_MM), mm(TRIM_H_MM), stroke=1, fill=0)
    c.restoreState()


def draw_front_pdf(c):
    c.setFillColor(HexColor(ESPRESSO))
    c.rect(0, 0, mm(PAGE_W_MM), mm(PAGE_H_MM), stroke=0, fill=1)

    c.setFillColor(HexColor("#4A3D37"))
    c.rect(0, 0, mm(PAGE_W_MM), mm(13), stroke=0, fill=1)

    c.setStrokeColor(HexColor(CHAMPAGNE))
    c.setLineWidth(mm(0.18))
    c.line(mm(12), mm(36.5), mm(45), mm(36.5))

    draw_spaced_pdf(
        c,
        "CHICAGO PHOTOGRAPHER",
        mm(PAGE_W_MM / 2),
        mm(38.1),
        "HelveticaNeueCustom" if "HelveticaNeueCustom" in pdfmetrics.getRegisteredFontNames() else "Helvetica",
        6.0,
        1.6,
        MUTED,
    )

    draw_spaced_pdf(
        c,
        "INNA BURTNYK",
        mm(PAGE_W_MM / 2),
        mm(18.2),
        "DidotCustom" if "DidotCustom" in pdfmetrics.getRegisteredFontNames() else "Times-Roman",
        27.5,
        -0.1,
        CREAM,
    )

    draw_spaced_pdf(
        c,
        "PHOTOGRAPHY",
        mm(PAGE_W_MM / 2),
        mm(13.6),
        "HelveticaNeueCustom" if "HelveticaNeueCustom" in pdfmetrics.getRegisteredFontNames() else "Helvetica",
        6.2,
        2.8,
        CHAMPAGNE,
    )


def draw_back_pdf(c):
    c.setFillColor(HexColor(CREAM))
    c.rect(0, 0, mm(PAGE_W_MM), mm(PAGE_H_MM), stroke=0, fill=1)

    c.setFillColor(HexColor("#EFE0C6"))
    c.rect(0, 0, mm(PAGE_W_MM), mm(11.5), stroke=0, fill=1)

    c.setFillColor(HexColor(BURGUNDY))
    c.rect(mm(76), 0, mm(20), mm(PAGE_H_MM), stroke=0, fill=1)

    font_serif = "DidotCustom" if "DidotCustom" in pdfmetrics.getRegisteredFontNames() else "Times-Roman"
    font_sans = "HelveticaNeueCustom" if "HelveticaNeueCustom" in pdfmetrics.getRegisteredFontNames() else "Helvetica"
    font_sans_bold = "Helvetica-Bold"

    c.setFillColor(HexColor(INK))
    c.setFont(font_serif, 16)
    c.drawString(mm(10), mm(38.4), "Inna Burtnyk")
    draw_spaced_pdf(c, "PHOTOGRAPHY", mm(23.5), mm(35.2), font_sans, 5.2, 1.8, BURGUNDY)

    c.setStrokeColor(HexColor(BURGUNDY))
    c.setLineWidth(mm(0.2))
    c.line(mm(10), mm(31.5), mm(43), mm(31.5))

    details = [
        ("IG", "@innaburtnyk_ph"),
        ("T", "+1 872 296 9976"),
        ("L", "Chicago"),
    ]
    y = 25.7
    for label, value in details:
        c.setFillColor(HexColor(BURGUNDY))
        c.circle(mm(11.3), mm(y + 0.8), mm(1.45), stroke=0, fill=1)
        c.setFillColor(HexColor(CREAM))
        c.setFont(font_sans_bold, 3.6)
        c.drawCentredString(mm(11.3), mm(y + 0.25), label)
        c.setFillColor(HexColor(INK))
        c.setFont(font_sans, 7.0)
        c.drawString(mm(15), mm(y), value)
        y -= 6.1

    c.setFillColor(HexColor("#FFF8EC"))
    c.roundRect(mm(51.3), mm(12.9), mm(28.8), mm(33.2), mm(1.5), stroke=0, fill=1)
    qr = ImageReader(str(QR_PATH))
    c.drawImage(qr, mm(53.2), mm(15.0), width=mm(25.0), height=mm(28.7), preserveAspectRatio=True, mask="auto")

    draw_spaced_pdf(c, "SCAN FOR INSTAGRAM", mm(64.4), mm(9.1), font_sans, 4.6, 0.8, BURGUNDY)


def make_pdf():
    register_fonts()
    c = canvas.Canvas(str(PDF_PATH), pagesize=(mm(PAGE_W_MM), mm(PAGE_H_MM)))
    c.setTitle("Inna Burtnyk Photography Business Card")
    c.setAuthor("Inna Burtnyk")
    draw_front_pdf(c)
    c.showPage()
    draw_back_pdf(c)
    c.save()


def draw_spaced_pil(draw, text, center_x, y, font, fill, spacing=0):
    widths = [draw.textlength(ch, font=font) for ch in text]
    total = sum(widths) + max(0, len(text) - 1) * spacing
    x = center_x - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += w + spacing


def preview_front():
    w, h = px(PAGE_W_MM), px(PAGE_H_MM)
    img = Image.new("RGB", (w, h), ESPRESSO)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, h - px(13), w, h], fill="#4A3D37")
    draw.line([px(12), px(PAGE_H_MM - 36.5), px(45), px(PAGE_H_MM - 36.5)], fill=CHAMPAGNE, width=px(0.18))

    didot = pil_font("/System/Library/Fonts/Supplemental/Didot.ttc", px(8.7))
    sans = pil_font("/System/Library/Fonts/HelveticaNeue.ttc", px(2.1))
    sans_small = pil_font("/System/Library/Fonts/HelveticaNeue.ttc", px(1.9))

    draw_spaced_pil(draw, "CHICAGO PHOTOGRAPHER", w / 2, px(PAGE_H_MM - 39.4), sans_small, MUTED, px(0.55))
    draw_spaced_pil(draw, "INNA BURTNYK", w / 2, px(PAGE_H_MM - 25.0), didot, CREAM, px(0.0))
    draw_spaced_pil(draw, "PHOTOGRAPHY", w / 2, px(PAGE_H_MM - 16.0), sans, CHAMPAGNE, px(0.95))
    img.save(FRONT_PNG, dpi=(PNG_DPI, PNG_DPI))


def preview_back():
    w, h = px(PAGE_W_MM), px(PAGE_H_MM)
    img = Image.new("RGB", (w, h), CREAM)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, h - px(11.5), w, h], fill="#EFE0C6")
    draw.rectangle([px(76), 0, w, h], fill=BURGUNDY)

    didot = pil_font("/System/Library/Fonts/Supplemental/Didot.ttc", px(5.2))
    sans = pil_font("/System/Library/Fonts/HelveticaNeue.ttc", px(2.25))
    sans_small = pil_font("/System/Library/Fonts/HelveticaNeue.ttc", px(1.65))
    sans_bold = pil_font("/System/Library/Fonts/HelveticaNeue.ttc", px(1.45))

    draw.text((px(10), px(PAGE_H_MM - 42.7)), "Inna Burtnyk", font=didot, fill=INK)
    draw_spaced_pil(draw, "PHOTOGRAPHY", px(23.5), px(PAGE_H_MM - 37.5), sans_small, BURGUNDY, px(0.6))
    draw.line([px(10), px(PAGE_H_MM - 31.5), px(43), px(PAGE_H_MM - 31.5)], fill=BURGUNDY, width=max(1, px(0.2)))

    details = [
        ("IG", "@innaburtnyk_ph"),
        ("T", "+1 872 296 9976"),
        ("L", "Chicago"),
    ]
    y = 25.7
    for label, value in details:
        cx, cy = px(11.3), px(PAGE_H_MM - (y + 0.8))
        r = px(1.45)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BURGUNDY)
        bbox = draw.textbbox((0, 0), label, font=sans_bold)
        draw.text((cx - (bbox[2] - bbox[0]) / 2, cy - (bbox[3] - bbox[1]) / 2 - px(0.15)), label, font=sans_bold, fill=CREAM)
        draw.text((px(15), px(PAGE_H_MM - y - 2.0)), value, font=sans, fill=INK)
        y -= 6.1

    panel = [px(51.3), px(PAGE_H_MM - 46.1), px(80.1), px(PAGE_H_MM - 12.9)]
    draw.rounded_rectangle(panel, radius=px(1.5), fill="#FFF8EC")
    qr = Image.open(QR_PATH).convert("RGBA")
    qr.thumbnail((px(25.0), px(28.7)), Image.Resampling.LANCZOS)
    img.paste(qr, (px(53.2), px(PAGE_H_MM - 43.7)), qr)
    draw_spaced_pil(draw, "SCAN FOR INSTAGRAM", px(64.4), px(PAGE_H_MM - 10.7), sans_small, BURGUNDY, px(0.25))
    img.save(BACK_PNG, dpi=(PNG_DPI, PNG_DPI))


if __name__ == "__main__":
    if not QR_PATH.exists():
        raise FileNotFoundError(QR_PATH)
    make_pdf()
    preview_front()
    preview_back()
    print(PDF_PATH)
    print(FRONT_PNG)
    print(BACK_PNG)
