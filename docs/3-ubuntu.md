## คำสั่งบน Ubuntu

### 1. ติดตั้งเครื่องมือที่ต้องใช้
```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv
```

### 2. สร้าง virtual environment และติดตั้ง huggingface_hub
Ubuntu รุ่นใหม่ (23.04 ขึ้นไป) ไม่ให้ `pip install` ลงระบบโดยตรง จึงควรใช้ venv

```bash
python3 -m venv ~/hf-env
source ~/hf-env/bin/activate
pip install -U huggingface_hub
```

### 3. ดาวน์โหลดโมเดล
```bash
hf download iapp/OpenThai2.2-OCR-Text-20261127 --local-dir OpenThai2.2-OCR-Text
```

ไฟล์จะอยู่ในโฟลเดอร์ `OpenThai2.2-OCR-Text` ตรงที่คุณรันคำสั่ง

### ข้อควรรู้
- **เปิดเทอร์มินัลใหม่:** ต้องรัน `source ~/hf-env/bin/activate` ก่อนใช้คำสั่ง `hf` อีกครั้ง
- **ถ้าขึ้น `hf: command not found`:** แสดงว่า venv ยังไม่ได้ activate หรือ huggingface_hub เป็นรุ่นเก่า ลองรัน `pip install -U huggingface_hub` ใหม่ หรือใช้ `huggingface-cli download` แทน
- **ถ้าโมเดลต้องล็อกอิน:** รัน `hf auth login` แล้วใส่ token จาก Hugging Face

### วิธีทางเลือก: ใช้ git
```bash
sudo apt install -y git git-lfs
git lfs install
git clone https://huggingface.co/iapp/OpenThai2.2-OCR-Text-20261127 OpenThai2.2-OCR-Text
```

ถ้าดาวน์โหลดเสร็จแล้วอยากให้ช่วยเขียนโค้ด Python สำหรับรัน OCR ด้วยโมเดลนี้ บอกได้เลยครับ
