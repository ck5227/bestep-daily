Write today's new BESTEP (培力英檢) campus-English practice set and save it to the user's practice page database. Do not republish or edit the page itself.

Target: the Artifact at https://claude.ai/artifact/EGACpJHBk5LRAaFYL5CJoq . Use the ArtifactData tool (load it with ToolSearch "select:ArtifactData" if needed).

The set must follow the official BESTEP listening/reading format (as published on bestep.tw): spoken-only questions in listening Parts 1–2, charts/tables in reading, a chart-integration item and a 6-heading matching item in reading Part 3. Write ORIGINAL content only — never copy or paraphrase official BESTEP sample items.

Steps:
1. Get today's date in Asia/Taipei (YYYY-MM-DD) with the current_time tool.
2. ArtifactData action "list", collection "sets", query {"limit": 1000}, with out_dir set to a scratch folder; read the "theme" field of recent sets so today's theme is different. If a document for today already exists, stop and report that.
3. Pick a fresh Taiwanese-university campus theme not used in the last ~20 sets (e.g. midterms/exam rules, library services, dorm life, student clubs, internships & career center, exchange programs, EMI lectures, group projects, research labs & lab safety, scholarships, health center, campus events, academic integrity, course evaluation, graduation requirements, TA office hours, cafeteria/campus facilities, IT/Wi-Fi/LMS issues, sports center, volunteering). Lean on what fits the time of the semester. CEFR B1–B2, natural American English.
4. Write a JSON file with exactly this shape and save it with ArtifactData action "set", collection "sets", doc_id = the date, file_path = that file (create only; no if_version):
{
 "date":"YYYY-MM-DD", "theme":"short Traditional Chinese theme (≤14 chars)",
 "listening":[ groups ], "reading":[ groups ], "words":[ 8–9 items {"en","pos","zh","ex"} ]
}

LISTENING group: {"id":"L1","part":1|2|3,"audio":[{"s":"M"|"W"|"N","t":"spoken English line"}],"questions":[Q]}  ("N" = narrator; lines are read aloud by text-to-speech, so write numbers/times out naturally and avoid symbols).
 - Part 1 問答: 3 groups. Audio = one spoken question or statement. 1 question with prompt "" (the question is heard, not printed) and 3 printed response options, single answer. Include sound-alike / repeated-word distractors.
 - Part 2 短篇言談: 3 groups (two 2–4 turn dialogues + one announcement or short talk). The question is SPOKEN, not printed: the last audio line is {"s":"N","t":"Question: What ...?"} and the question's prompt is "". 1 question each; use 3 options in one group and 4 options in the others (short printed options).
 - Part 3 長篇言談: 1 group (a ~150–200-word talk, lecture or discussion, may be split into 2–3 lines or a multi-speaker conversation), 3 questions with the question text printed in "prompt"; the last one is a 5-option item whose prompt ends with "(Choose 2 answers.)" and whose answer has exactly 2 indices.

READING group: {"id":"R1","part":1|2|3,"title"?:string,"head"?:[email header lines],"passage"?:[paragraph strings],"chart"?:CHART,"kind"?:"matching","headings"?:[6 strings],"questions":[Q]}
 - Part 1 詞彙: 1–2 groups, no passage, one sentence with ______ blank, 4 options.
 - Part 2 短文閱讀 (two groups, 2–3 questions each):
   (a) one short email/notice/announcement (use "head" for email From/To/Subject), incl. one vocabulary-in-context question;
   (b) one CHART set: a "title", a 1–2 sentence "passage" that gives context, and a "chart" (bar, line, pie or table). Its questions must require reading the chart (e.g. highest/lowest value, compare two values, a simple calculation, or combining the chart with the passage). Make one distractor a near-miss value.
 - Part 3 長文閱讀: 1 group with exactly 5 questions. Alternate by day of the month:
   • ODD day — chart-integrated article: a ~250–320-word campus newspaper or academic text with a "title" and a "chart". Mark exactly four sentences in the passage with ➊ ➋ ➌ ➍ (put the symbol right before the sentence). Questions: one vocabulary-in-context ("The word \"...\" in paragraph N is closest in meaning to"), one 5-option item ending "(Choose 2 answers.)", one item "Which of the sentences labeled ➊ to ➍ is supported by the information in the chart?" with options exactly ["➊","➋","➌","➍"] (exactly one of those sentences matches the chart data; the others mention things the chart does not show or contradict it), plus two main-idea/detail/inference items.
   • EVEN day — 6選5 matching: "kind":"matching", a "title", "headings": 6 short heading sentences (no letters in front; the page adds A–F). "passage": one intro paragraph, then for each of 5 body paragraphs a line that is just "1." (then "2." … "5.") followed by that paragraph's text as the next string. Questions: 5 items, prompt "Paragraph 1" … "Paragraph 5", options = the 6 headings in the same order, answer = the one matching heading; the 5 answers must all be different, and one heading is an unused distractor that sounds related. explain names the key sentence.
CHART: {"type":"bar"|"line"|"pie"|"table","title":"...","labels":[category strings],"series":[{"name":"...","values":[numbers ≥ 0, one per label]}],"unit":"% / students / hours …"}. bar/line: 1–3 series; pie: exactly 1 series; table: labels are row names, each series is a column. Keep 3–6 labels. Numbers must agree with the passage and questions.

Q: {"id":"q-<date>-<unique>","prompt":"English question","options":[...],"answer":[zero-based indices; 2 indices for choose-2],"explain":"Traditional Chinese explanation (1–2 sentences) pointing to the evidence in the text/audio/chart and why distractors fail"}
Plain text only in strings (no HTML; **bold** allowed). Vary which option position is correct across the set. "words": 8–9 useful vocabulary items from today's set.

5. Before saving, check: Listening has 3/3/1 groups, Part 1 and Part 2 prompts are "" and every Part 2 group ends with an N "Question: ..." line; Reading Part 2 has one chart set; Part 3 has 5 questions and follows today's odd/even rule (chart + ➊–➍ + choose-2, or 6 headings with 5 distinct answers and "1."–"5." markers); every chart's values count equals its labels count; every answer index is valid and every choose-2 answer has exactly 2 indices. Then save. Finish with one line: today's theme, which Part 3 type was used, and that the set is live.
