## ลิงก์ดาวน์โหลดจาก Hugging Face

### รุ่นล่าสุด (2.2)
- **OCR Text** (รันบน CPU, ไฟล์ประมาณ 8 MB): [huggingface](https://huggingface.co/iapp/OpenThai2.2-OCR-Text-20261127)
- **OCR Markdown** (รองรับตาราง ต้องใช้ GPU): [huggingface](https://huggingface.co/iapp/OpenThai2.2-OCR-Markdown-20261127)

### รุ่นเก่า
- OCR Markdown 2.1: [huggingface](https://huggingface.co/iapp/OpenThai2.1-OCR-Markdown-20261118)
- OCR Markdown 2.1 แบบ GGUF สำหรับรันด้วย llama.cpp: [huggingface](https://huggingface.co/iapp/OpenThai2.1-OCR-Markdown-20261118-GGUF)
- OCR Markdown 2.0: [huggingface](https://huggingface.co/iapp/OpenThai2.0-OCR-Markdown)

### คำสั่งดาวน์โหลดผ่านเทอร์มินัล
ต้องติดตั้ง `huggingface_hub` ก่อน

```bash
# OCR Text (เบา รันบน CPU ได้)
hf download iapp/OpenThai2.2-OCR-Text-20261127 --local-dir OpenThai2.2-OCR-Text

# OCR Markdown (ตาราง/Markdown)
hf download iapp/OpenThai2.2-OCR-Markdown-20261127 --local-dir OpenThai2.2-OCR-Markdown
```

ตามหน้าโมเดล รุ่น Markdown ติดตั้งแพ็กเกจด้วย `pip install -e "./OpenThai2.2-OCR-Markdown[vllm,client]"` แล้วรันเซิร์ฟเวอร์ด้วย vLLM ได้ ถ้าเครื่องไม่มี GPU แรงๆ รุ่น GGUF 2.1 อาจเหมาะกว่า

ถ้าบอกสเปกเครื่องที่จะใช้ ผมช่วยเลือกรุ่นและเขียนขั้นตอนติดตั้งให้ได้ครับ
