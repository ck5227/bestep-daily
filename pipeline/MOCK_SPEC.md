# BESTEP 全真模擬考：題目檔格式

每份模擬考是一個 JSON 檔：`raw/mocks/<YYYY-MM-DD>.json`（日期 = 出題當天，台灣時間）。
寫完一定要跑 `python validate_mock.py raw/mocks/<date>.json`，通過才可發佈。

## 規格（對照 bestep.tw「測驗題型」與「例題與解析」，2026-12 核對）

- 聽力 35 題（約 35 分鐘，滿分 140）
  - Part 1 問答：第 1–10 題。10 個題組，各 1 題，3 選 1。題目只播放不印出：`prompt` 留空字串，問句寫在 `audio`。
  - Part 2 短篇言談：第 11–20 題。10 個題組（短對話、廣播、Podcast 片段、語音留言），各 1 題，3 選 1 或 4 選 1（兩種都要出現）。官方題目也是**只播放、不印出**：`prompt` 留空字串，`audio` 最後一句由旁白念出問題，例如 `{"s":"N","t":"Question: What will the woman probably do next?"}`。
  - Part 3 長篇言談：第 21–35 題，共 15 題。4–5 段較長的多人討論或獨白（課堂講解、說明會、語音留言），每段 2–4 題（例如 4+4+4+3），4 選 1；題目印出。至少 2 題是 5 選 2 複選題（5 個選項，`answer` 有 2 個索引，`prompt` 結尾寫 "(Choose 2 answers.)"）。
- 閱讀 35 題（約 50 分鐘，滿分 140）
  - Part 1 詞彙：第 1–5 題。5 個題組，各 1 題，4 選 1，`prompt` 句中空格寫成 `______`。
  - Part 2 短文閱讀：第 6–20 題，共 15 題。5 個題組，每篇短文**或圖表**後 2–4 題（例如 3+3+3+3+3），4 選 1。至少 2 組是圖表題組：帶 `chart`（或 `table`），`passage` 只寫 1–2 句說明圖表來源與內容，題目要讀圖才能答（數值比較、趨勢、最高最低、與說明句結合推論）。其餘是 Email、公告、網路文章、雜誌短文等。
  - Part 3 長文閱讀：第 21–35 題，共 15 題，3 個題組：
    - 第 1、2 篇長文（約 350–450 字的知識性或議題性文章）各 5 題，4 選 1，每篇至少 1 題 5 選 2。至少 1 篇帶 `chart`（或 `table`），文中用 ➊➋➌➍ 標出四個句子，並出一題 "Which of the sentences labeled ➊ to ➍ is supported by the chart?"（選項就是 "➊"、"➋"、"➌"、"➍"）。另建議 1 題 "What word is "…" in paragraph N closest in meaning to?"。
    - 第 3 篇是**配合題（6 選 5）**：群組加 `"kind": "matching"` 和 `"headings": [6 個段落小標，不要自己加 A–F 字母]`；文章有 1 段引言、5 段主體段落，每段主體前一行寫 "1."～"5."；5 題的 `prompt` 寫 "Paragraph 1"～"Paragraph 5"，`options` 就是同樣 6 個小標（同順序），每題 1 個正解，5 題正解互不相同，多出 1 個小標是干擾項。

## 內容要求

- 全部是大學校園、國際學程、實習或職場情境（課務、宿舍、社團、圖書館、實習、交換、行政公告、學術講座、勞動生產力、AI 等議題文章），主題混合，不要和前幾份重複。
- 難度約 CEFR A2–B2（Part 3 可到 C1 字彙），干擾選項要有道理（同音字、重複關鍵字、時間地點錯置），不能一眼看穿。
- 全部是原創題，不可抄官方例題或模擬試題。
- 每題 `explain` 用繁體中文，說明正解依據並點出主要干擾選項為什麼錯；圖表題要寫出用到的數字。
- 聽力 `audio` 的每句 `t` 只寫要朗讀的英文；數字、時間、房號用英文念法寫出（例如 "three thirty", "room two oh five"），方便語音合成。說話者 `s`：`M` 男、`W` 女、`N` 旁白／廣播。
- `answer` 是 0 起算的選項索引陣列。各題正解位置要平均分散（A/B/C/D 都要常出現）。

## 圖表格式 `chart`

```json
{"type": "line|bar|pie|table", "title": "Weekly Library Visits by Time of Day",
 "labels": ["Mon", "Tue", "Wed"], "unit": "visits",
 "series": [{"name": "Morning", "values": [120, 95, 140]}, {"name": "Evening", "values": [210, 260, 180]}]}
```

- 數值都 ≥ 0（長條圖、折線圖從 0 起算）；每個 series 的 `values` 數量要等於 `labels`。`pie` 只放 1 個 series。
- 也可用舊的 `table`：`{"caption", "headers", "rows"}`（每列欄數等於 headers）。

## JSON 結構

```json
{
  "type": "mock",
  "id": "mock-2026-11-06",
  "date": "2026-11-06",
  "theme": "全真模擬考 第 1 回",
  "words": [ {"en": "deadline", "pos": "n.", "zh": "截止期限", "ex": "The deadline is Friday."} ],
  "listening": [
    {"id": "L1", "part": 1,
     "audio": [{"s": "W", "t": "Where can I pick up my student ID?"}],
     "questions": [{"id": "m1106-l01", "prompt": "", "options": ["...", "...", "..."], "answer": [2], "explain": "..."}]},
    {"id": "L11", "part": 2,
     "audio": [{"s": "M", "t": "..."}, {"s": "W", "t": "..."}, {"s": "N", "t": "Question: Why is the man calling?"}],
     "questions": [{"id": "m1106-l11", "prompt": "", "options": ["...", "...", "...", "..."], "answer": [1], "explain": "..."}]}
  ],
  "reading": [
    {"id": "R1", "part": 1,
     "questions": [{"id": "m1106-r01", "prompt": "Please ______ the form by Friday.", "options": ["submit", "admit", "commit", "permit"], "answer": [0], "explain": "..."}]},
    {"id": "R7", "part": 2, "title": "Student Survey Results",
     "passage": ["The chart below shows how 800 first-year students got to campus last semester."],
     "chart": {"type": "bar", "title": "...", "labels": ["Bus", "Scooter", "Bike", "Walk"], "unit": "%", "series": [{"name": "Students", "values": [38, 27, 20, 15]}]},
     "questions": [ ... ]},
    {"id": "R23", "part": 3, "kind": "matching", "title": "...",
     "headings": ["heading 1", "heading 2", "heading 3", "heading 4", "heading 5", "heading 6"],
     "passage": ["intro paragraph", "1.", "body paragraph 1", "2.", "body paragraph 2", "3.", "...", "4.", "...", "5.", "..."],
     "questions": [{"id": "m1106-r31", "prompt": "Paragraph 1", "options": ["(same 6 headings)"], "answer": [5], "explain": "..."}]}
  ]
}
```

`words` 放 8–12 個本回重要單字。題目 `id` 全卷不可重複。`head`、`title`、`table`、`chart` 可省略（但上面規定要有圖表的題組不能省）。
