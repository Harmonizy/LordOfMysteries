# สถานะงาน

## เผยแพร่แล้ว (ช่องน้องขจีน้อย, public)

| สาย | ตัวเอก | ด้านดี | ด้านมืด |
|---|---|---|---|
| นักทำนาย | โนอาห์ | ep02 https://youtu.be/znigavjpbik | ep03 https://youtu.be/963AmeZjc4o |
| นักจารกรรม | มิรา | ep04 https://youtu.be/6dz5cBTjEn8 | ep05 https://youtu.be/bODGeJvT0nc |
| สัตว์ประหลาด | นิกซ์ | ep06 https://youtu.be/xWZ9Ea1bg1g | ep07 https://youtu.be/sjLgQgdFn5U |
| ผู้ฝึกหัด | ฟินน์ | ep08 https://youtu.be/XGWwm3ytPVM | ep09 https://youtu.be/Pz_s2eZg_oY |
| นักปรุงยา | เฮเซล | ep10 https://youtu.be/Uo6sYCEiMVI | ep11 เสร็จแล้ว ยังไม่เผยแพร่ |

## ต่อไป

- ep11 เฮเซล ด้านมืด "ขวดที่ไม่มีฉลาก" (`ep11-apothecary-dark/`): การ์ดผ่านครบ 10 ใบ ทำคลิปเสร็จแล้ว รอผู้กำกับดูและสั่งเผยแพร่ ข้อความสำหรับ YouTube อยู่ใน `youtube-th.md` ของคลิป
- ลำดับงานของคลิปใหม่: ทำตาม `DIRECTOR.md` ข้อ 50 (แบบอย่างคือ ep10 ผู้กำกับ "พอใจสุดๆ")

## วิธีเผยแพร่ (vidIQ, ข้อ 32)

1. `vidiq_video_upload` ด้วยชื่อไฟล์ แล้วอัปไฟล์ด้วย curl ไปยัง URL ที่ได้ แล้วเรียก `vidiq_video_upload(uploadId)` จนพร้อม
2. `vidiq_social_post_draft_create`: YOUTUBE, category 24, public, ชื่อ แท็ก และคำบรรยายจาก `youtube-th.md` ของคลิป ไม่ต้องใส่ `containsSyntheticMedia` (ผู้กำกับตอบเองใน Studio)
3. `vidiq_social_post_publish` แล้วเช็กด้วย `vidiq_social_post_status`
4. ใส่ลิงก์ในตารางข้างบนและใน `youtube-th.md` อัปได้วันละ 3 คลิป ไม่ใช้บริการที่เสียเงินโดยไม่ถามก่อน
