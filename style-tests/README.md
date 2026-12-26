# ทดสอบสไตล์ (แบบละ 5 วินาที)

## ชุดที่ 1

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

แบบ 04, 05, 09 ตัดออกแล้ว เพราะไม่เข้ากับธีมเรื่อง

## ชุดที่ 2: 3D มีใบหน้าตัวละคร

| ไฟล์ | สไตล์ | ช่วงเรื่องที่เหมาะ |
|---|---|---|
| 11-semireal | อนิเมะ semi-real กลางสายฝน | เปิดตัวตัวเอก |
| 12-animetoon | อนิเมะ cel shading | จังหวะเท่ |
| 13-claymation | ดินน้ำมัน stop motion | ชีวิตประจำวัน, ดื่มน้ำยา |
| 14-porcelain | หน้ากากกระเบื้องแตก | ไร้หน้า, สลับตัวตน |
| 15-lowpoly | Low poly | เมืองและการเดินทาง |
| 16-clockwork | หุ่นกลไกทองเหลือง | เครื่องจักรไอน้ำ, โบสถ์ |
| 17-stainedglass | กระจกสีในวิหาร | เทพและศาสนา |
| 18-engraving3d | ภาพพิมพ์ลายเส้นวิคตอเรียน | ปูพื้นประวัติศาสตร์ |
| 19-spirit | อนุภาควิญญาณ | การมองเห็นวิญญาณ, เสียการควบคุม |

ทุกแบบใช้ใบหน้าอนิเมะ semi-real เดียวกัน ตา คิ้ว ปาก วาดด้วย `paintedFace()` ใน `lib/man3d.js` หัวและผมปั้นด้วย `tools/make_head.py` (ออกแบบเอง) แล้วเก็บเป็น mesh ใน `models/`

Render (รันในโฟลเดอร์นี้):

```bash
node ../.claude/skills/cinematic-3d-video/scripts/render.mjs 08-manga.html --root .. --out 08-manga.mp4 --size 1080p --fps 24 --sfx sfx/08-manga.json --loudnorm --qa
```

ฟอนต์ไทยใน `fonts/` ใช้สัญญาอนุญาต SIL OFL (ดู `fonts/OFL-*.txt`) ไฟล์ MP4 ไม่ได้เก็บใน git
