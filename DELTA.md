# DELTA v1 → v2 (6708-lib)

patch-v1-v2.db, 618,496 B, verified: prev + patch == new (logical hash daacf667ade79de79feae606fbf2fa70ff9543014709a6f0c16b5c3f0ae6dafe).

## Counts (all upsert_/delete_ tables; tables not listed = 0 rows)

| table | rows |
|---|---|
| `delete_author` | 4 |
| `delete_book_author` | 9 |
| `delete_line` | 10 |
| `delete_line_content` | 10 |
| `delete_line_toc` | 10 |
| `upsert_author` | 4 |
| `upsert_book` | 10 |
| `upsert_book_author` | 9 |
| `upsert_category` | 1 |
| `upsert_line` | 10 |
| `upsert_line_content` | 10 |
| `upsert_line_toc` | 10 |
| `upsert_schema_meta` | 1 |

All other tables: 0 (77 empty upsert_/delete_ tables).

## `delete_author` (4)

- {"id": 431} — removed: {"id": 431, "name": "רבי י־הודה נג'אר"}
- {"id": 753} — removed: {"id": 753, "name": "רבי י־הודה הלר"}
- {"id": 1091} — removed: {"id": 1091, "name": "רבי י־הודה ליב מזקילקוב"}
- {"id": 1118} — removed: {"id": 1118, "name": "רבי י־הודה ליב אלתר מגור"}

## `delete_book_author` (9)

- {"bookId": 5908, "authorId": 431} — removed: {"bookId": 5908, "authorId": 431}
- {"bookId": 6372, "authorId": 753} — removed: {"bookId": 6372, "authorId": 753}
- {"bookId": 7660, "authorId": 1091} — removed: {"bookId": 7660, "authorId": 1091}
- {"bookId": 7661, "authorId": 1091} — removed: {"bookId": 7661, "authorId": 1091}
- {"bookId": 7816, "authorId": 1118} — removed: {"bookId": 7816, "authorId": 1118}
- {"bookId": 7817, "authorId": 1118} — removed: {"bookId": 7817, "authorId": 1118}
- {"bookId": 7818, "authorId": 1118} — removed: {"bookId": 7818, "authorId": 1118}
- {"bookId": 7819, "authorId": 1118} — removed: {"bookId": 7819, "authorId": 1118}
- {"bookId": 8149, "authorId": 1091} — removed: {"bookId": 8149, "authorId": 1091}

## `delete_line` (10)

- {"id": 4171285} — removed: {"id": 4171285, "bookId": 5908, "lineIndex": 1, "heRef": "למודי ד 2", "tocEntryId": null, "charCount": 16}
- {"id": 4599885} — removed: {"id": 4599885, "bookId": 6372, "lineIndex": 1, "heRef": "קונטרס הספקות 2", "tocEntryId": null, "charCount": 14}
- {"id": 5204665} — removed: {"id": 5204665, "bookId": 6754, "lineIndex": 543, "heRef": "סוד קיומנו או המחנך 544", "tocEntryId": null, "charCount": 163}
- {"id": 6156981} — removed: {"id": 6156981, "bookId": 7660, "lineIndex": 1, "heRef": "ליקוטי מהרי״ל על כתובות 2", "tocEntryId": null, "charCount": 23}
- {"id": 6157038} — removed: {"id": 6157038, "bookId": 7661, "lineIndex": 1, "heRef": "ליקוטי מהרי״ל על קידושין 2", "tocEntryId": null, "charCount": 23}
- {"id": 6289620} — removed: {"id": 6289620, "bookId": 7816, "lineIndex": 1, "heRef": "שפת אמת על ברכות 2", "tocEntryId": null, "charCount": 24}
- {"id": 6289691} — removed: {"id": 6289691, "bookId": 7817, "lineIndex": 1, "heRef": "שפת אמת על עירובין 2", "tocEntryId": null, "charCount": 24}
- {"id": 6290256} — removed: {"id": 6290256, "bookId": 7818, "lineIndex": 1, "heRef": "שפת אמת על פסחים 2", "tocEntryId": null, "charCount": 24}
- {"id": 6291185} — removed: {"id": 6291185, "bookId": 7819, "lineIndex": 1, "heRef": "שפת אמת על שבת 2", "tocEntryId": null, "charCount": 24}
- {"id": 7777317} — removed: {"id": 7777317, "bookId": 8149, "lineIndex": 1, "heRef": "ליקוטי מהרי״ל על התורה 2", "tocEntryId": null, "charCount": 23}

## `delete_line_content` (10)

- {"id": 4171285} — removed: {"id": 4171285, "content": "רבי י־הודה נג'אר"}
- {"id": 4599885} — removed: {"id": 4599885, "content": "רבי י־הודה הלר"}
- {"id": 5204665} — removed: {"id": 5204665, "content": "ה) מהי כונת ר' י־הודה בסמניו? המלים דצ“ך עד”ש באח\"ב אין להן כל מובן, כי אם סתם ראשי תבות של המכות, ודבר זה גם נער יכול לעשות, ומה בא התנא הגדול ר' י־הודה להשמיענו?"}
- {"id": 6156981} — removed: {"id": 6156981, "content": "רבי י־הודה ליב מזקילקוב"}
- {"id": 6157038} — removed: {"id": 6157038, "content": "רבי י־הודה ליב מזקילקוב"}
- {"id": 6289620} — removed: {"id": 6289620, "content": "רבי י־הודה ליב אלתר מגור"}
- {"id": 6289691} — removed: {"id": 6289691, "content": "רבי י־הודה ליב אלתר מגור"}
- {"id": 6290256} — removed: {"id": 6290256, "content": "רבי י־הודה ליב אלתר מגור"}
- {"id": 6291185} — removed: {"id": 6291185, "content": "רבי י־הודה ליב אלתר מגור"}
- {"id": 7777317} — removed: {"id": 7777317, "content": "רבי י־הודה ליב מזקילקוב"}

## `delete_line_toc` (10)

- {"lineId": 4171285} — removed: {"lineId": 4171285, "tocEntryId": 888591}
- {"lineId": 4599885} — removed: {"lineId": 4599885, "tocEntryId": 1035037}
- {"lineId": 5204665} — removed: {"lineId": 5204665, "tocEntryId": 1163102}
- {"lineId": 6156981} — removed: {"lineId": 6156981, "tocEntryId": 1280171}
- {"lineId": 6157038} — removed: {"lineId": 6157038, "tocEntryId": 1280188}
- {"lineId": 6289620} — removed: {"lineId": 6289620, "tocEntryId": 1304434}
- {"lineId": 6289691} — removed: {"lineId": 6289691, "tocEntryId": 1304457}
- {"lineId": 6290256} — removed: {"lineId": 6290256, "tocEntryId": 1304612}
- {"lineId": 6291185} — removed: {"lineId": 6291185, "tocEntryId": 1304801}
- {"lineId": 7777317} — removed: {"lineId": 7777317, "tocEntryId": 1659064}

## `upsert_author` (4)

- {"id": 1194} — added: {"id": 1194, "name": "רבי יהודה נג'אר"}
- {"id": 1195} — added: {"id": 1195, "name": "רבי יהודה הלר"}
- {"id": 1196} — added: {"id": 1196, "name": "רבי יהודה ליב מזקילקוב"}
- {"id": 1197} — added: {"id": 1197, "name": "רבי יהודה ליב אלתר מגור"}

## `upsert_book` (10)

- {"id": 5908} — `contentHash`: 145785376301294541 → 6535757844654796
- {"id": 6372} — `contentHash`: -7082317224210722318 → 7482265079057348700
- {"id": 6754} — `contentHash`: -3240652648369946371 → 1267570943415903480
- {"id": 7660} — `contentHash`: -4525897095785194940 → 4562998044406094666
- {"id": 7661} — `contentHash`: 8999179609577858665 → -865136312631272368
- {"id": 7816} — `contentHash`: 113965227706128864 → 1434730878571110473
- {"id": 7817} — `contentHash`: -3664541344850831997 → 6027061512064947883
- {"id": 7818} — `contentHash`: -1744359761482568744 → -3493289354132914716
- {"id": 7819} — `contentHash`: 2834086682230115274 → 1704804198838970770
- {"id": 8149} — `contentHash`: -2365022484246508048 → 3506010671633508595

## `upsert_book_author` (9)

- {"bookId": 5908, "authorId": 1194} — added: {"bookId": 5908, "authorId": 1194}
- {"bookId": 6372, "authorId": 1195} — added: {"bookId": 6372, "authorId": 1195}
- {"bookId": 7660, "authorId": 1196} — added: {"bookId": 7660, "authorId": 1196}
- {"bookId": 7661, "authorId": 1196} — added: {"bookId": 7661, "authorId": 1196}
- {"bookId": 7816, "authorId": 1197} — added: {"bookId": 7816, "authorId": 1197}
- {"bookId": 7817, "authorId": 1197} — added: {"bookId": 7817, "authorId": 1197}
- {"bookId": 7818, "authorId": 1197} — added: {"bookId": 7818, "authorId": 1197}
- {"bookId": 7819, "authorId": 1197} — added: {"bookId": 7819, "authorId": 1197}
- {"bookId": 8149, "authorId": 1196} — added: {"bookId": 8149, "authorId": 1196}

## `upsert_category` (1)

- {"id": 1666} — `heShortDesc`: "ליקוטי רבי י־הודה ליב מזקילקוב על הש\"ס." → "ליקוטי רבי יהודה ליב מזקילקוב על הש\"ס."; `heDesc`: "ליקוטי רבי י־הודה ליב מזקילקוב על הש\"ס." → "ליקוטי רבי יהודה ליב מזקילקוב על הש\"ס."

## `upsert_line` (10)

- {"id": 7934870} — added: {"id": 7934870, "bookId": 5908, "lineIndex": 1, "heRef": "למודי ד 2", "tocEntryId": null, "charCount": 15}
- {"id": 7934871} — added: {"id": 7934871, "bookId": 6372, "lineIndex": 1, "heRef": "קונטרס הספקות 2", "tocEntryId": null, "charCount": 13}
- {"id": 7934872} — added: {"id": 7934872, "bookId": 6754, "lineIndex": 543, "heRef": "סוד קיומנו או המחנך 544", "tocEntryId": null, "charCount": 161}
- {"id": 7934873} — added: {"id": 7934873, "bookId": 7660, "lineIndex": 1, "heRef": "ליקוטי מהרי״ל על כתובות 2", "tocEntryId": null, "charCount": 22}
- {"id": 7934874} — added: {"id": 7934874, "bookId": 7661, "lineIndex": 1, "heRef": "ליקוטי מהרי״ל על קידושין 2", "tocEntryId": null, "charCount": 22}
- {"id": 7934875} — added: {"id": 7934875, "bookId": 7816, "lineIndex": 1, "heRef": "שפת אמת על ברכות 2", "tocEntryId": null, "charCount": 23}
- {"id": 7934876} — added: {"id": 7934876, "bookId": 7817, "lineIndex": 1, "heRef": "שפת אמת על עירובין 2", "tocEntryId": null, "charCount": 23}
- {"id": 7934877} — added: {"id": 7934877, "bookId": 7818, "lineIndex": 1, "heRef": "שפת אמת על פסחים 2", "tocEntryId": null, "charCount": 23}
- {"id": 7934878} — added: {"id": 7934878, "bookId": 7819, "lineIndex": 1, "heRef": "שפת אמת על שבת 2", "tocEntryId": null, "charCount": 23}
- {"id": 7934879} — added: {"id": 7934879, "bookId": 8149, "lineIndex": 1, "heRef": "ליקוטי מהרי״ל על התורה 2", "tocEntryId": null, "charCount": 22}

## `upsert_line_content` (10)

- {"id": 7934870} — added: {"id": 7934870, "content": "רבי יהודה נג'אר"}
- {"id": 7934871} — added: {"id": 7934871, "content": "רבי יהודה הלר"}
- {"id": 7934872} — added: {"id": 7934872, "content": "ה) מהי כונת ר' יהודה בסמניו? המלים דצ“ך עד”ש באח\"ב אין להן כל מובן, כי אם סתם ראשי תבות של המכות, ודבר זה גם נער יכול לעשות, ומה בא התנא הגדול ר' יהודה להשמיענו?"}
- {"id": 7934873} — added: {"id": 7934873, "content": "רבי יהודה ליב מזקילקוב"}
- {"id": 7934874} — added: {"id": 7934874, "content": "רבי יהודה ליב מזקילקוב"}
- {"id": 7934875} — added: {"id": 7934875, "content": "רבי יהודה ליב אלתר מגור"}
- {"id": 7934876} — added: {"id": 7934876, "content": "רבי יהודה ליב אלתר מגור"}
- {"id": 7934877} — added: {"id": 7934877, "content": "רבי יהודה ליב אלתר מגור"}
- {"id": 7934878} — added: {"id": 7934878, "content": "רבי יהודה ליב אלתר מגור"}
- {"id": 7934879} — added: {"id": 7934879, "content": "רבי יהודה ליב מזקילקוב"}

## `upsert_line_toc` (10)

- {"lineId": 7934870} — added: {"lineId": 7934870, "tocEntryId": 888591}
- {"lineId": 7934871} — added: {"lineId": 7934871, "tocEntryId": 1035037}
- {"lineId": 7934872} — added: {"lineId": 7934872, "tocEntryId": 1163102}
- {"lineId": 7934873} — added: {"lineId": 7934873, "tocEntryId": 1280171}
- {"lineId": 7934874} — added: {"lineId": 7934874, "tocEntryId": 1280188}
- {"lineId": 7934875} — added: {"lineId": 7934875, "tocEntryId": 1304434}
- {"lineId": 7934876} — added: {"lineId": 7934876, "tocEntryId": 1304457}
- {"lineId": 7934877} — added: {"lineId": 7934877, "tocEntryId": 1304612}
- {"lineId": 7934878} — added: {"lineId": 7934878, "tocEntryId": 1304801}
- {"lineId": 7934879} — added: {"lineId": 7934879, "tocEntryId": 1659064}

## `upsert_schema_meta` (1)

- {"key": "db_version"} — `value`: "1" → "2"

