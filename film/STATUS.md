# สถานะงาน

## เผยแพร่แล้ว (ช่องน้องขจีน้อย, public)

| สาย | ตัวเอก | ด้านดี | ด้านมืด |
|---|---|---|---|
| นักทำนาย | โนอาห์ | ep02 https://youtu.be/znigavjpbik | ep03 https://youtu.be/963AmeZjc4o |
| นักจารกรรม | มิรา | ep04 https://youtu.be/6dz5cBTjEn8 | ep05 https://youtu.be/bODGeJvT0nc |
| สัตว์ประหลาด | นิกซ์ | ep06 https://youtu.be/xWZ9Ea1bg1g | ep07 https://youtu.be/sjLgQgdFn5U |
| ผู้ฝึกหัด | ฟินน์ | ep08 https://youtu.be/XGWwm3ytPVM | ep09 https://youtu.be/Pz_s2eZg_oY |
| นักปรุงยา | เฮเซล | ep10 https://youtu.be/Uo6sYCEiMVI | ep11 ยังไม่ได้ทำ |

## ต่อไป

- ep11 เฮเซล ด้านมืด "ขวดที่ไม่มีฉลาก" (`plans/hazel-dark.md`): ตารางพลังเสร็จ "โครงเรื่องผ่าน" การ์ดใบที่ 1 ลุงอีไล 3D ผ่านแล้ว ใบที่ 2 ร้านของลุง ผ่านแล้ว ใบที่ 3 นอร่า ผ่านแล้วทั้ง 2D และ 3D ใบที่ 4 นาฬิกาของภรรยา ผ่านแล้ว ใบที่ 5 ขวด ผ่านแล้ว ใบที่ 6 สมุดและจดหมาย ผ่านแล้ว ใบที่ 7 ลุงจอส กัส ถ้วยชา ผ้าพันแผล ผ่านแล้ว ใบที่ 8 ท่าใหม่ของเฮเซล ผ่านแล้ว ใบที่ 9 ท่าเรือตอนเช้าและเรือ ผ่านแล้ว คนและของใช้สเกลใหม่ตามข้อ 15ค (lib/draw2d/size.js) ใบที่ 10 ไพ่กลับหัว โรงละครกระดาษ การ์ดจบ ผ่านแล้ว การ์ดครบ ต่อไปเขียนบทและเสียง
- ลำดับงานของคลิปใหม่: ทำตาม `DIRECTOR.md` ข้อ 50 (แบบอย่างคือ ep10 ผู้กำกับ "พอใจสุดๆ")

## วิธีเผยแพร่ (vidIQ, ข้อ 32)

1. `vidiq_video_upload` ด้วยชื่อไฟล์ แล้วอัปไฟล์ด้วย curl ไปยัง URL ที่ได้ แล้วเรียก `vidiq_video_upload(uploadId)` จนพร้อม
2. `vidiq_social_post_draft_create`: YOUTUBE, category 24, public, ชื่อ แท็ก และคำบรรยายจาก `youtube-th.md` ของคลิป ไม่ต้องใส่ `containsSyntheticMedia` (ผู้กำกับตอบเองใน Studio)
3. `vidiq_social_post_publish` แล้วเช็กด้วย `vidiq_social_post_status`
4. ใส่ลิงก์ในตารางข้างบนและใน `youtube-th.md` อัปได้วันละ 3 คลิป ไม่ใช้บริการที่เสียเงินโดยไม่ถามก่อน
