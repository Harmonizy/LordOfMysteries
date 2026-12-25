# ทดสอบสไตล์ 10 แบบ (แบบละ 5 วินาที)

ทุกคลิปใช้ตัวละครเดียวกัน (สุภาพบุรุษหมวกทรงสูงไร้หน้า) และประโยคเดียวกัน
"ยิ่งแข็งแกร่ง ยิ่งใกล้เป็นปีศาจ" เพื่อให้เทียบสไตล์กันได้ตรง ๆ

| ไฟล์ | สไตล์ | เทคนิค |
|---|---|---|
| 01-fog3d | 3D cinematic วังเหนือหมอก | Three.js |
| 02-miniature3d | 3D เมืองจิ๋วของเล่นสีพาสเทล | Three.js |
| 03-papertheatre | โรงละครกระดาษตัดซ้อนชั้น | Canvas 2D |
| 04-nangtalung | หนังตะลุง | Canvas 2D |
| 05-inkwash | หมึกจีนบนกระดาษสา | GLSL shader |
| 06-goldengraving | ไพ่ทาโรต์ลายแกะสีทอง | GLSL shader |
| 07-kinetictype | ตัวอักษรเคลื่อนไหว | Canvas 2D |
| 08-manga | มังงะขาวดำ | Canvas 2D |
| 09-pixelart | พิกเซลอาร์ตแบบเกม RPG | Canvas 2D 320x180 |
| 10-newscollage | หนังสือพิมพ์ตัดแปะ stop motion | Canvas 2D 8 ภาพ/วินาที |

Render (รันในโฟลเดอร์นี้):

```bash
node ../.claude/skills/cinematic-3d-video/scripts/render.mjs 08-manga.html --root .. --out 08-manga.mp4 --size 1080p --fps 24 --sfx sfx/08-manga.json --loudnorm --qa
```

ฟอนต์ไทยใน `fonts/` ใช้สัญญาอนุญาต SIL OFL (ดู `fonts/OFL-*.txt`) ไฟล์ MP4 ไม่ได้เก็บใน git
