import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("business_card", ROOT / "generate_business_card.py")
business_card = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(business_card)


business_card.TRIM_W_MM = 88.9
business_card.TRIM_H_MM = 50.8
business_card.BLEED_MM = 3.175
business_card.PAGE_W_MM = business_card.TRIM_W_MM + business_card.BLEED_MM * 2
business_card.PAGE_H_MM = business_card.TRIM_H_MM + business_card.BLEED_MM * 2
business_card.SAFE_MM = 6.35

business_card.PDF_PATH = ROOT / "inna-burtnyk-business-card-print-us-3.5x2in-bleed.pdf"
business_card.FRONT_PNG = ROOT / "inna-burtnyk-business-card-front-us-preview.png"
business_card.BACK_PNG = ROOT / "inna-burtnyk-business-card-back-us-preview.png"


if __name__ == "__main__":
    business_card.make_pdf()
    business_card.preview_front()
    business_card.preview_back()
    print(business_card.PDF_PATH)
    print(business_card.FRONT_PNG)
    print(business_card.BACK_PNG)
