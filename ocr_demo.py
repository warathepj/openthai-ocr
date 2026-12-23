import sys

MODEL_DIR = "OpenThai2.2-OCR-Text"
sys.path.insert(0, MODEL_DIR)

from runtime.line_engine import LineOCR

ocr = LineOCR(MODEL_DIR, threads=1)

r = ocr.read("page.png")  # รับได้ทั้ง path, bytes, BGR ndarray หรือ PIL image

print(r["text"])  # ข้อความทั้งหน้า เรียงตามลำดับการอ่าน

for line in r["lines"]:
    print(f'{line["confidence"]:.2f} | {line["text"]}')
    # line["box"] = พิกัดกรอบ (ตามพิกัดของภาพต้นฉบับ), line["row"] = ลำดับแถว