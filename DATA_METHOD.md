# Data and method

CityMETER · Non-bank รุ่น 0.1.1 · เผยแพร่ครั้งแรก 26 ธ.ค. 2569 · ชุดข้อมูล CityMETER Non-bank Thailand จากทะเบียนวิจัย `research.TH.non-bank` ทั่วประเทศ อ่านแหล่งข้อมูล 25 ธ.ค. 2569 และอ่านชุดที่คัดสำหรับเดโม 26 ธ.ค. 2569

เก็บ `web-master.xlsx` นอกคลังโค้ด ค่า SHA-256 ของสมุดงานรุ่นนี้คือ `63261800c172ada83ae90afd76033d151d14394ca2e9b84052514f635865632e` ข้อมูลใน `data/shops.json` เก็บแบบคอลัมน์ ให้ใช้ `js/rows.js` อ่านกลับเป็นรายการก่อนนับ

## 1. วิธีนับ

สาขาเดียวกันอาจปรากฏทั้งในทะเบียนที่บริษัทจดไว้และในรายชื่อบนเว็บของแบรนด์ ถ้านำมาบวกกันจะนับสาขาซ้ำ `scripts/select-listings.py` จึงเลือก **แหล่งเดียวต่อแบรนด์** ตามลำดับนี้

- **ก. ใช้รายชื่อบนเว็บแบรนด์** เมื่อมีรายชื่อสาขาและเงื่อนไขที่ตรวจแล้วไม่ห้ามหรือจำกัดการนำไปใช้ ใช้พิกัดที่แบรนด์ให้มากับรายชื่อนั้น
- **ข. ใช้ทะเบียนสำหรับแบรนด์อื่น** เลือกจากทะเบียนสาขานิติบุคคลของกรมพัฒนาธุรกิจการค้า ทะเบียนพิโกไฟแนนซ์ของสำนักงานเศรษฐกิจการคลัง ณ 18 ก.ย. 2569 หรือทะเบียนใบอนุญาตของธนาคารแห่งประเทศไทย ณ 23 ก.ย. 2569 จุดที่คำนวณจากที่อยู่จดทะเบียนแสดงด้วยหมุดกลวงและคำว่า “ตำแหน่งโดยประมาณ” ห้ามใช้ชี้อาคาร
- **ค. เว้นแบรนด์ที่ไม่มีแหล่งทดแทน** สมหวัง เงินสั่งได้ · ซิงเกอร์ · เอมันนี่ · ไมโครลิสซิ่ง ยังไม่มีในเดโม เพราะรายชื่อบนเว็บจำกัดการนำไปใช้และไม่มีแถวในทะเบียนที่ใช้แทนได้ จึงยังสรุปไม่ได้ว่าแบรนด์เหล่านี้มีสาขาในพื้นที่ใดบ้าง

หลังเลือกแหล่งแล้ว ชุดข้อมูลมี **24,838 รายการ** ตัวกรองเริ่มต้นแสดงทุกรายการตามที่เจ้าของขอ รวมรายการที่ไม่นับเป็นสาขาพร้อมเหตุผล

**สาขาและสำนักงาน** นับหนึ่งแห่งต่อสาขา สำนักงาน หรือตัวแทนที่แบรนด์ลงไว้ รวม 24,354 แห่งจาก 1,223 แบรนด์ ส่วนชุดทั้งหมดมี 1,276 แบรนด์ นับแบรนด์ด้วยรหัสที่ไม่ซ้ำในขอบเขตที่เลือก

**จุดอื่นหรือรอยืนยัน** มี 484 รายการ แบ่งเป็นจุดบริการหรือสำนักงานที่ไม่ใช่สาขา 406 รายการ และจุดของพันธมิตรที่ไม่ใช่สาขา 78 รายการ ตารางนี้แจกแจงรายการชุดเดียวกันตามเหตุผล จึงไม่บวกซ้ำกับยอดข้างต้น

| เหตุที่ไม่รวมในสาขาและสำนักงาน | รายการ |
|---|---:|
| ร้านทองที่รับไถ่ถอน | 349 |
| ตัวแทนขายรถ | 78 |
| ที่อยู่ตามใบอนุญาตที่ไม่ใช่สาขา | 51 |
| เลานจ์ | 4 |
| ศูนย์ปฏิบัติการ | 2 |

ข้อค้นพบแรกแสดงการกระจุกตัวของแบรนด์หรือรายการตามตัวกรอง ใช้ชุดก่อนเลือกพื้นที่เป็นตัวหารและระบุหน่วยให้ตรงกับตัวตั้ง เมื่อเหลือแบรนด์เดียว ให้ดูจำนวนรายการของแบรนด์นั้น หากต้องการนับเฉพาะสาขาให้เลือก “สาขาและสำนักงาน” ด้วย

## 2. กลุ่มร้าน

ตัวกรองบนหน้าเว็บใช้คำว่า “ประเภทสินเชื่อ” ตารางแยกจำนวนทั้งหมดออกจากจำนวนที่ผ่านเกณฑ์สาขาและสำนักงาน

| ประเภทสินเชื่อ | ทุกรายการ | สาขาและสำนักงาน |
|---|---:|---:|
| สินเชื่อทะเบียนรถ | 21,693 | 21,690 |
| พิโกไฟแนนซ์และนาโนไฟแนนซ์ | 1,798 | 1,798 |
| เช่าซื้อรถและลีสซิ่ง | 665 | 583 |
| บริการการเงินอื่น | 393 | 0 |
| บัตรเครดิตและสินเชื่อบุคคล | 286 | 280 |
| สินเชื่อธุรกิจและที่อยู่อาศัย | 3 | 3 |

กลุ่มบริการการเงินอื่นเป็นร้านทองที่รับไถ่ถอนและที่อยู่ตามใบอนุญาต จึงไม่มีรายการที่นับเป็นสาขาและสำนักงาน

ตัวอย่างการอ่านรายแบรนด์ ตารางต่อไปนี้ใช้ทุกรายการหลังเลือกแหล่ง รวมจุดอื่นหรือรอยืนยันด้วย

| แบรนด์ | รายการ |
|---|---:|
| เมืองไทย แคปปิตอล | 8,738 |
| ศรีสวัสดิ์ | 5,657 |
| เงินไชโย | 1,976 |
| เงินติดล้อ | 1,952 |
| ศักดิ์สยามลิสซิ่ง | 1,116 |
| เงินเทอร์โบ | 1,001 |
| นิ่มลีสซิ่ง | 462 |
| เฮงลิสซิ่ง | 459 |
| ทองมาเงินไป | 349 |
| ชัยฤทธิ์ ลีสซิ่ง | 270 |
| ชูเกียรติ ลีสซิ่ง | 101 |
| สตาร์ มันนี่ | 98 |

## 3. แหล่งของรายการ

| แหล่ง | รายการ | วันที่ของข้อมูล |
|---|---:|---|
| ทะเบียนสาขานิติบุคคล กรมพัฒนาธุรกิจการค้า | 19,226 | ทะเบียนไม่ระบุวันที่ของตัวเอง อ่าน 25 ธ.ค. 2569 |
| รายชื่อสาขาบนเว็บของแบรนด์ | 3,763 | อ่าน 25 ธ.ค. 2569 |
| ทะเบียนพิโกไฟแนนซ์ สำนักงานเศรษฐกิจการคลัง | 1,798 | 18 ก.ย. 2569 |
| ทะเบียนใบอนุญาต ธนาคารแห่งประเทศไทย | 51 | 23 ก.ย. 2569 |

วันที่อ่านแหล่งข้อมูลต่างจากวันที่สาขาเปิดให้บริการ แสดงลิงก์สาธารณะเมื่อไม่มีข้อมูลติดต่อหรือข้อมูลส่วนบุคคลในลิงก์ ถ้ามี ให้ระบุเพียงชื่อแหล่ง

## 4. พิกัด

มีหมุดบนแผนที่ 19,130 รายการ สถานะพิกัดแยกจากสถานะสาขา หมุดที่ต้องตรวจเพิ่มจึงไม่ใช่ตัวเลขเดียวกับยอดจุดอื่นหรือรอยืนยัน

| ชนิดพิกัด | รายการ | วิธีอ่าน |
|---|---:|---|
| พิกัดที่แบรนด์เผยแพร่ | 2,857 | พิกัดจากต้นทาง ยังไม่ได้สำรวจทางเข้า |
| ตำแหน่งโดยประมาณจากที่อยู่ | 15,790 | หมุดกลวง อาจอยู่กลางตำบล ห้ามระบุอาคารจากหมุดนี้ |
| พิกัดที่แบรนด์เผยแพร่และยังต้องตรวจ | 402 | ตรวจหลักฐานเพิ่มก่อนใช้ระบุตำแหน่ง |
| จุดอ้างอิงสถานที่ | 81 | แสดงตำแหน่งของสถานที่โดยรวม |
| ไม่มีจุด | 5,708 | คงไว้ในตารางและยอดพื้นที่ที่ระบุได้ |

## 5. สถานที่

มี 185 รายการเชื่อมกับ 127 สถานที่ ใช้รหัสสถานที่จาก CityMETER · Shopping Center เมื่อชื่อสาขาหรือที่อยู่ระบุศูนย์และจังหวัดตรงกัน ระยะใกล้กันอย่างเดียวไม่พอ

การเชื่อมกับสถานที่กับการใช้จุดของสถานที่เป็นคนละเรื่อง มี 81 รายการใช้จุดอ้างอิงของสถานที่ ส่วนรายการที่ยังไม่เชื่อมอาจอยู่ในศูนย์ได้ แต่ยังไม่มีหลักฐานพอ

รายการที่ผูกกับศูนย์แต่จุดของตัวเองห่างจากศูนย์เกิน 1 กม. วาดที่จุดอ้างอิงของศูนย์ เพราะร้านในศูนย์อยู่ไกลกว่านั้นไม่ได้

### อาคาร 3 มิติของศูนย์ทั้งไซต์

ชุดรูปอาคารมี 89 รูป ครอบคลุม 46 สถานที่ ใช้ดูอาคารในบริเวณศูนย์โดยรวม ไม่ระบุชั้น ห้อง หรือประตูของสาขา

`js/shell/venue-campus.js` อ่านขอบเขตของศูนย์จาก CityMETER · Shopping Center ใช้รูปอาคารจาก OpenStreetMap ก่อน และใช้ข้อมูลอาคารของ CityMETER ในส่วนที่ขาด ความสูงที่วาดใช้ประกอบภาพเท่านั้น

### อาคาร 3 มิติของรายการที่มีจุดของตัวเอง

สำหรับสาขาที่มีพิกัดของตัวเอง ให้แยกอาคารที่จุดตกอยู่กับอาคารใกล้เคียง การแสดงอาคารใกล้เคียงไม่ยืนยันว่ามีสาขาอยู่ในนั้น และไม่เปลี่ยนพิกัดที่ใช้นับพื้นที่ ห้ามผูกหมุดโดยประมาณกับอาคาร

## 6. ย่าน

ใช้ขอบเขตร่างจากทะเบียนย่านกลาง CityMETER ผ่าน CityMETER · Commercial District ตรวจว่าจุดอยู่ในขอบเขตย่านใด ชุดนี้มี 1,511 รายการใน 361 ย่าน

ย่านใช้เปรียบเทียบบริเวณการค้า ไม่ใช่เขตการปกครอง หากมีเพียงรหัสตำบล ห้ามนำจุดกลางตำบลไปยืนยันว่าร้านอยู่ในย่านใดย่านหนึ่ง

## 7. จังหวัด

ข้อมูลครอบคลุม 77 จังหวัด เริ่มจากชื่อจังหวัดในทะเบียนที่ตรงกับชื่อทางการ หากขาด ให้ตรวจจังหวัดของสถานที่ที่เชื่อมด้วยรหัส พิกัดที่ใช้ได้ แล้วจึงตรวจชื่อจังหวัดที่เขียนไว้ชัดเจนในข้อมูลต้นทาง บันทึกหลักฐานที่ใช้ ไม่เดาจากชื่ออำเภอหรือรหัสไปรษณีย์เพียงอย่างเดียว

### เขต/อำเภอ และแขวง/ตำบล

ใช้ชื่อและขอบเขตจาก CityMETER · Administrative Area เพื่อดูแผนที่และนับรายการ ไม่ใช้แทนเอกสารแนวเขตตามกฎหมาย

| การระบุพื้นที่ | รายการ |
|---|---:|
| ระบุเขตหรืออำเภอได้ | 24,764 |
| ระบุแขวงหรือตำบลได้ | 24,736 |
| ในจำนวนที่ระบุแขวงหรือตำบลได้ ใช้รหัส | 24,732 |
| ในจำนวนที่ระบุแขวงหรือตำบลได้ ใช้จุด | 4 |
| ระบุแขวงหรือตำบลไม่ได้เพราะไม่มีจุดให้ใช้ | 102 |

ใช้รหัสพื้นที่ก่อน เมื่อไม่มีรหัสจึงตรวจจุดกับขอบเขต รายการที่ไม่มีหมุดยังนับในตำบลได้เมื่อมีรหัส ส่วนรายการที่ยังระบุพื้นที่ย่อยไม่ได้ ให้คงไว้ในระดับที่ทราบ ห้ามกระจายไปตามพื้นที่ใกล้เคียง

## 8. โลโก้

มีโลโก้ 62 แบรนด์จากทั้งหมด 1,276 แบรนด์ในชุดที่คัดสำหรับเดโม จับคู่ไฟล์ด้วยรหัสแบรนด์และตรวจ SHA-256 กับทะเบียนก่อนใช้ ถ้าไม่มีไฟล์ที่ยืนยันได้ให้แสดงชื่อ คงสีและสัดส่วนเดิมของเครื่องหมาย

โลโก้สถานที่จับคู่ด้วยรหัสของ CityMETER · Shopping Center สิทธิ์ในเครื่องหมายยังเป็นของเจ้าของแต่ละราย

## 9. สี

ใช้สเกลจำนวนของ LDS และแสดงหน่วยในคำอธิบายสี อ่านสีคู่กับตัวเลขและชื่อพื้นที่เสมอ ค่าศูนย์หมายถึงตรวจนับแล้วไม่พบในชุดที่เลือก ส่วนข้อมูลที่ยังไม่ทราบให้แยกด้วยลายเส้นและข้อความ

## 10. บริบทของพื้นที่

จำนวนคนในทะเบียนมาจากทะเบียนราษฎรผ่าน CityMETER · Administrative Area ใน `../administrativearea/data/trend/population-pack/<CODE>.json` ใช้ข้อมูลระดับประเทศ จังหวัด หรืออำเภอเมื่อมีข้อมูลของระดับนั้น เปรียบเทียบเฉพาะงวดและนิยามที่ตรงกัน

จำนวนคนในทะเบียนเป็นบริบทของพื้นที่ ใช้แทนจำนวนลูกค้าหรือแนวโน้มจำนวนสาขาไม่ได้

## 11. สิ่งที่ไม่เผยแพร่

ไม่นำเบอร์โทร อีเมล บัญชีติดต่อ ที่อยู่ ชื่อบุคคล บันทึกผู้วิจัย หรือลิงก์เข้าพื้นที่ทำงานวิจัยไปไว้ในไฟล์สาธารณะ ตรวจทั้งข้อความและลิงก์

## 12. ข้อจำกัด

- ทะเบียนนิติบุคคลอาจยังมีสาขาที่ปิดแล้ว และรายชื่อบางแบรนด์มีข้อจำกัดในการนำไปใช้ ชุดนี้จึงไม่ใช่สำมะโนสาขาที่เปิดจริง
- ตำแหน่งโดยประมาณอาจเป็นจุดกลางตำบล จุดของศูนย์ใช้บอกบริเวณเท่านั้น ต้องตรวจอาคารและทางเข้าก่อนเดินทาง
- ห้ามใช้จำนวนสาขาบอกยอดสินเชื่อ จำนวนลูกค้า รายได้ หนี้ หรือความเสี่ยงของคนในพื้นที่
- การเปิดดูแหล่งสาธารณะได้ไม่ให้สิทธิ์เผยแพร่ซ้ำหรือใช้เชิงพาณิชย์โดยอัตโนมัติ

## 13. สร้างข้อมูลใหม่

เริ่มจากคำสั่ง `python3 -I scripts/select-listings.py --export <โฟลเดอร์ CSV ของแท็บในทะเบียนวิจัย> --out <web-master.xlsx นอก repo>` แล้วใช้สมุดงานที่ได้เป็น `--master` ของขั้นถัดไป

กำหนดตัวแปรในเชลล์ให้ชี้ไปยังโฟลเดอร์ต้นทางและสำเนาคลังโค้ดที่ใช้ ตรวจค่า SHA-256 ของสมุดงานกับใบรับของรอบนั้น ตัวอย่างนี้ใช้วันที่และค่าแฮชของรุ่นนี้

```sh
set -eu
MASTER="${WORK_DIR}/web-master.xlsx"
python3 -I scripts/select-listings.py --export "$CSV_DIR" --out "$MASTER"
python3 -I scripts/build-data.py --master "$MASTER" --master-sha256 63261800c172ada83ae90afd76033d151d14394ca2e9b84052514f635865632e \
  --commercialdistrict "$COMMERCIALDISTRICT" --shoppingcenter "$SHOPPINGCENTER" \
  --luxury "$LUXURYBRANDS" --read-on 2026-12-26
python3 -I scripts/build-brand-logos.py --master "$MASTER" --library "$LOGO_LIBRARY" --read-on 2026-12-26
python3 -I scripts/build-venue-logos.py --shoppingcenter "$SHOPPINGCENTER" --read-on 2026-12-26
npm test
```

ให้ `WORK_DIR` อยู่นอกคลังโค้ด ถ้าพบข้อมูลผิดให้แก้ที่ทะเบียนวิจัย ส่งออกใหม่ แล้วสร้างข้อมูลและโลโก้ตามลำดับ ห้ามแก้ผลลัพธ์ใน `data/` ด้วยมือ

## Names, links, buildings and people round a point (release 0.1.2)

- **A name typed.** The list under the search box is made in the browser from the data of this page (`js/find.js`) and from the names of provinces, districts and subdistricts of CityMETER · Administrative Area (`data/market/names.json`). A name written another way, on the other keyboard layout or with a word one or two keys off is still found; a guess stands apart under its own heading. A press opens the view the name means, and nothing in the data changes.
- **The building of a pin.** While nothing is open, a close view colours the building each point stands in, else the nearest one within 25 m. Footprints are OpenStreetMap, or CityMETER Building V4 where the unit rules say so. It does not confirm that the place occupies that building. CityMETER’s buildings are waited for 2.5 seconds at most; until they come, or when the service does not answer, OpenStreetMap’s are drawn in their place.
- **Where this kind of business gathers.** The market section names the neighbourhoods of this kind, what they stand with and the places that look the same and have none, from `data/market/zones/nonbank.json` of CityMETER · Administrative Area (its DATA_METHOD, section 28). They are drawn from the points of this page and are no administrative area. Standing near is an observation, not a cause.
- **All the places of one brand or one company.** A view about one of them shows every place it has here and says first how they stand by province. It counts what this page holds under the filters that are on; it is not the whole network of the brand.
- **People round a point.** About how many people live within a distance of a point comes from CityMETER · Resident: the registered people of November 2026, shared over the buildings that should be homes, in squares of about 180 m. It is an estimate, rounded to two figures. It says nothing about who passes by, who buys, or tenants and workers registered elsewhere.
- **Kept places.** A place kept with «เก็บ» stays in the reader's own browser; which place it is, is never sent.

## Counting the use of the page (release 0.1.3)

When the page is left, one line of numbers goes to citymeter.pages.dev itself: which page, its language, a small or a wide screen, opened from another page of the site, by a link or by itself, first time, again or often, the seconds it was on screen, and how many times something was opened, found by typing, shared, kept, compared or followed (`js/shell/tally.js` holds the whole list). There is no name of a place in it, no words typed, no address, no code for a reader or a device, and no cookie; nothing ties one line to another. The lines are kept for up to three months, and totals after that. A line under the answer says so and turns it off for that browser; a browser that asks not to be tracked is not counted, and neither is a copy of the page on another site.

## What stands round them, and what customers say (release 0.1.4)

- **What stands round them** (`why` in `data/market/zones/nonbank.json` of CityMETER · Administrative Area; its DATA_METHOD, section 28): up to 900 places of this kind, each set against two businesses of another kind in the same district, like it inside or outside a shopping centre. Only what differs clearly is said, with the middle value of either side: people living near, students, markets, a main road and so on. It says what is there, not why they came.
- **What customers told those who asked** (`asked`): surveys, studies and interviews, each with its page, year, country and who was asked. An answer from another country says so. It is what those people said there and then, not the customers of every shop.
- **Registered people to December 2030** on the card of a neighbourhood are the middle of the projection. Until the release before this one the card gave the low end of its range, about 3 percentage points lower.

## How the published page receives the register (release 0.1.5)

- **The whole country first.** Every record with what a view of the country needs: its name, its area, its figures, and its point rounded to two decimals of a degree (about 1 km). Counts, lists, searches and shared links read this file alone.
- **The rest by province.** The exact point and what only the record's own panel says (its sources and links) come when a reader opens a record, a province or a district, or moves the map close enough for a kilometre to be seen (zoom 9). A record opens on its exact point; subdistricts are counted on exact points.
- **Nothing is dropped.** The file in this repository is whole. Where the site is put together it is divided and proved to make the same register again; a part of another release is never mixed in.
