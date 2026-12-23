## โค้ด Python สำหรับ OpenThai 2.2 OCR Text

โค้ดนี้อิงจากตัวอย่างในหน้าโมเดลบน [huggingface](https://huggingface.co/iapp/OpenThai2.2-OCR-Text-20261127) ส่วนที่เป็นของเสริมผมเขียนเพิ่มเอง (อ่านทั้งโฟลเดอร์ และ PDF)

### 1. ติดตั้งไลบรารี
เปิด venv เดิมก่อน (`source ~/hf-env/bin/activate`) แล้วรัน

```bash
pip install -r OpenThai2.2-OCR-Text/requirements.txt
```

ถ้าไม่มีไฟล์นี้หรือติดตั้งไม่ผ่าน ใช้ชุดนี้แทน (`onnxruntime` ใช้แทน `openvino` ได้)

```bash
pip install onnxruntime opencv-python-headless pyclipper numpy pillow
```

### 2. สคริปต์พื้นฐาน: อ่านรูปเดียว
บันทึกเป็น `ocr_demo.py` วางไว้ข้างโฟลเดอร์ `OpenThai2.2-OCR-Text`

```python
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
```

รันด้วย `python ocr_demo.py`

### 3. สคริปต์ใช้งานจริง: อ่านทั้งโฟลเดอร์แล้วบันทึกเป็น .txt
```python
import sys
from pathlib import Path

MODEL_DIR = "OpenThai2.2-OCR-Text"
sys.path.insert(0, MODEL_DIR)

from runtime.line_engine import LineOCR

IMG_EXT = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff", ".webp"}

def main(input_dir: str, output_dir: str, min_conf: float = 0.0):
    # join={"paragraphs": True} = เว้นบรรทัดระหว่างย่อหน้า (ตัวเลือกตามหน้าโมเดล)
    ocr = LineOCR(MODEL_DIR, threads=1, join={"paragraphs": True})

    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    for img in sorted(Path(input_dir).iterdir()):
        if img.suffix.lower() not in IMG_EXT:
            continue
        r = ocr.read(str(img))

        if min_conf > 0:
            text = "\n".join(l["text"] for l in r["lines"] if l["confidence"] >= min_conf)
        else:
            text = r["text"]

        (out / f"{img.stem}.txt").write_text(text, encoding="utf-8")
        print(f"OK  {img.name}  ({len(r['lines'])} บรรทัด)")

if __name__ == "__main__":
    # ตัวอย่าง: python ocr_batch.py ./images ./results
    main(sys.argv[1], sys.argv[2])
```

### 4. อ่านไฟล์ PDF (ส่วนเสริม ไม่ได้อยู่ในโมเดล)
โมเดลอ่านเป็นภาพ จึงต้องแปลง PDF เป็นภาพก่อน ใช้ PyMuPDF ได้

```bash
pip install pymupdf
```

```python
import sys
import fitz  # PyMuPDF

MODEL_DIR = "OpenThai2.2-OCR-Text"
sys.path.insert(0, MODEL_DIR)
from runtime.line_engine import LineOCR

ocr = LineOCR(MODEL_DIR, threads=1)

doc = fitz.open("document.pdf")
pages = []
for i, page in enumerate(doc, start=1):
    png = page.get_pixmap(dpi=200).tobytes("png")  # bytes ส่งเข้า ocr.read ได้โดยตรง
    pages.append(f"--- หน้า {i} ---\n" + ocr.read(png)["text"])

open("document.txt", "w", encoding="utf-8").write("\n\n".join(pages))
```

### ตัวเลือกที่ควรรู้
- **ภาพถ่ายจากมือถือ (กระดาษโค้ง/เอียง):** ติดตั้ง `pip install onnxruntime` แล้วโหลดโมเดลดัดภาพเพิ่ม
  ```bash
  hf download PaddlePaddle/UVDoc_onnx inference.onnx --local-dir dewarp
  ```
  จากนั้นสร้างเอนจินด้วย `LineOCR(MODEL_DIR, pre={"dewarp": True})` ตามที่ระบุใน [openthai](https://openthai.ai/en/openthai2p2-ocr) ผมไม่แน่ใจว่าโฟลเดอร์ `dewarp` ต้องอยู่ตรงไหนเมื่อใช้ `MODEL_DIR` ต่างจากโฟลเดอร์ปัจจุบัน ถ้าหาไฟล์ไม่เจอ ให้ลองรันสคริปต์จากภายในโฟลเดอร์โมเดล
- **ความเร็ว:** หน้าโมเดลแนะนำให้รันหลายโปรเซส โดยแต่ละโปรเซสใช้ `threads=1` ต่อหนึ่งคอร์
- **หมุนหน้าให้อัตโนมัติ:** `r["rotation"]` บอกจำนวนการหมุน 90° ที่ใช้ และ `r["text_angle"]` บอกมุมเอียงของข้อความ (ข้อมูลนี้ปรากฏในหน้าโมเดลรุ่น 2.0 รุ่น 2.2 น่าจะเหมือนกัน แต่ผมยังไม่ได้ยืนยัน)
- **ข้อจำกัด:** ไม่รองรับตาราง/Markdown และลายมือ ถ้าต้องใช้ให้ไปที่รุ่น OCR Markdown

ถ้ารันแล้วเจอ error ส่งข้อความ error มาได้เลยครับ ผมช่วยไล่ให้ได้
