# สถานะงาน

## เผยแพร่แล้ว (ช่องน้องขจีน้อย, public)

| สาย | ตัวเอก | ด้านดี | ด้านมืด |
|---|---|---|---|
| นักทำนาย | โนอาห์ | ep02 https://youtu.be/znigavjpbik | ep03 https://youtu.be/963AmeZjc4o |
| นักจารกรรม | มิรา | ep04 https://youtu.be/6dz5cBTjEn8 | ep05 https://youtu.be/bODGeJvT0nc |
| สัตว์ประหลาด | นิกซ์ | ep06 https://youtu.be/xWZ9Ea1bg1g | ep07 https://youtu.be/sjLgQgdFn5U |
| ผู้ฝึกหัด | ฟินน์ | ep08 https://youtu.be/XGWwm3ytPVM | ep09 https://youtu.be/Pz_s2eZg_oY |

## ต่อไป

- ep10 เฮเซล นักปรุงยา ด้านดี "ห้องที่สวยที่สุดในบ้าน" (`ep10-apothecary/`): การ์ดผ่านครบ 11 ใบ คลิปเสร็จแล้ว ส่งไฟล์ให้โหลด รอผู้กำกับสั่งเผยแพร่ เป็นคลิปแรกที่ใช้กฎข้อ 42–49
- ต่อจากนั้น: ep11 เฮเซล ด้านมืด (ยาขวดที่เธอไม่เคยบอกคนไข้ว่าใส่อะไรลงไป)
- ลำดับงานของคลิปใหม่: โครงเรื่อง → รายการทุกอย่างที่ขึ้นจอ เทียบกับ `cards.json` → การ์ดของสิ่งที่ยังไม่มี รวมถึงแผ่น 3D ของตัวเอก → ผู้กำกับให้ผ่าน → ฉาก → เรนเดอร์ → ส่งไฟล์ให้โหลด → เผยแพร่เมื่อผู้กำกับสั่ง

## วิธีเผยแพร่ (vidIQ, ข้อ 32)

1. `vidiq_video_upload` ด้วยชื่อไฟล์ แล้วอัปไฟล์ด้วย curl ไปยัง URL ที่ได้ แล้วเรียก `vidiq_video_upload(uploadId)` จนพร้อม
2. `vidiq_social_post_draft_create`: YOUTUBE, category 24, public, ชื่อ แท็ก และคำบรรยายจาก `youtube-th.md` ของคลิป ไม่ต้องใส่ `containsSyntheticMedia` (ผู้กำกับตอบเองใน Studio)
3. `vidiq_social_post_publish` แล้วเช็กด้วย `vidiq_social_post_status`
4. ใส่ลิงก์ในตารางข้างบนและใน `youtube-th.md` อัปได้วันละ 3 คลิป ไม่ใช้บริการที่เสียเงินโดยไม่ถามก่อน
