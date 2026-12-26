/**
 * CityMETER · Non-bank — what belongs to this dataset. Everything else in js/ is the code of the demo kind
 * (“branded shops”, docs/new-demo/STARTER.md of the demo hub) and reads its words from here.
 */

/** Identity. `key` is the dataset's name in the address (`d=`), the one CityMETER production uses. */
export const DATASET = Object.freeze({
  key: "nonBank",
  nameEn: "Non-bank",
  nameTh: "นอนแบงก์",
  nounTh: "สาขานอนแบงก์",
  nounEn: "non-bank branches",
  footName: "Non-bank Thailand",
  sourceTh: 'ชีตวิจัย CityMETER',
  sourceEn: 'CityMETER research register',
  repository: 'https://github.com/montri-th/nonbank',
});

/** The name the page uses to remember the reader's theme for this demo (index.html data-theme-key). */
export const THEME_KEY = "citymeter-nonbank-theme";

/**
 * Groups of the page, in the order of the categorical series (series.01–.06): what a lender's branch is mostly for
 * (scripts/dataset.json `segments`). Thai is the source text (English: js/lang-en.js).
 */
export const SEGMENTS = Object.freeze({
  title_loan: "สินเชื่อทะเบียนรถ",
  pico: "พิโกไฟแนนซ์และนาโนไฟแนนซ์",
  leasing: "เช่าซื้อรถและลีสซิ่ง",
  card_personal: "บัตรเครดิตและสินเชื่อบุคคล",
  business_home: "สินเชื่อธุรกิจและที่อยู่อาศัย",
  other: "บริการการเงินอื่น",
});

/** Short Thai labels for dense surfaces (matrix columns, chips). */
export const SEGMENT_SHORT = Object.freeze({
  title_loan: "ทะเบียนรถ",
  pico: "พิโก",
  leasing: "เช่าซื้อ",
  card_personal: "บัตรและบุคคล",
  business_home: "ธุรกิจและบ้าน",
  other: "อื่น ๆ",
  __unclassified__: 'ยังไม่จัดกลุ่ม',
});

/** Where a listing comes from, by the master's own source word: a brand's list or a named register. */
export const SOURCE_NAMES = Object.freeze({
  brand_official_locator: 'รายชื่อสาขาบนเว็บของแบรนด์',
  company_registry_branch: 'ทะเบียนสาขานิติบุคคล กรมพัฒนาธุรกิจการค้า',
  fpo_pico_finance_registry: 'ทะเบียนพิโกไฟแนนซ์ สำนักงานเศรษฐกิจการคลัง',
  bot_licence_registry_head_office: 'ทะเบียนใบอนุญาต ธนาคารแห่งประเทศไทย',
});

/** The area context the overview reads from CityMETER · Administrative Area (js/trend-view.js). */
export const CONTEXT = Object.freeze({"kind": "pack", "measure": "population", "th": "คนในทะเบียน", "en": "Registered population", "sourceTh": "ทะเบียนราษฎร (CityMETER production)", "sourceEn": "civil register (CityMETER production)", "unitTh": "คน", "grainTh": "รายเดือน", "path": "../administrativearea/data/trend/population-pack/<CODE>.json"});
