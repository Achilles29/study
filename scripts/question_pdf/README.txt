PDF import and essay questions — 2026-11-19

User flow
- Bank soal > Impor accepts PDF alongside TXT, CSV, DOCX and XLSX.
- Simulasi Ujian > Pilih soal > Impor uses the same bank/import preview.
- Download PDF contoh MTK from the template panel. The download is the exact
  docs/source/MTK.pdf supplied by the owner (32 questions, 30 PG + 2 essays).
- Select subject, grade, learning classification and usage rights. Inspect
  every question, key and extracted illustration before confirming import.
- PDF is a text PDF with numbered questions in one column, options A-C or A-D (may
  use multiple option columns), B. Uraian, Kunci Jawaban and B. Contoh Jawaban Uraian.
  English section headings are supported too: Multiple Choice, Written
  Response, Answer Key, and Sample Answers (see docs/source/Inggris.pdf).
  Raster images AND vector diagrams are cropped at 2x resolution, preserving
  small images. The supplied sample has five illustrated questions.
- Scanned PDFs need OCR first. Password-protected PDFs are rejected. Limit:
  3 MiB upload, 100 pages, 500 questions, 32 MiB/64M pixels extracted media.
  Arbitrary multi-column worksheets and cross-page questions are not a
  supported template. Structural errors block the entire batch. Keys are
  copied from the PDF, never inferred from the question.
- Optional final column jenis (pilihan_ganda / uraian) is supported by the
  tabular templates. TXT labels also support JENIS. Old 11/12-column files
  remain supported. Essays leave A-D blank and use KUNCI as reference answer.

Essay flow
- Bank authoring and course authoring support essays with a reference answer.
- Exam templates, independent practice and course practice select PG, essay,
  or mixed. Mixed draws randomly from the available pool (does not promise
  a fixed ratio). Existing sessions retain their immutable snapshots.
- Learners write up to 5,000 characters. Autosave, manual save, focus rules,
  deadlines and parent live permissions use the shared practice flow.
- PG-only sessions are immediately graded. Essays put the attempt into
  submitted status with no final numeric score until an administrator reviews.
- Kelola > Penilaian uraian is admin-only. All essay scores (0-100) and
  feedback are submitted together, protected by revision checks and a DB
  transaction. Final score is the average of per-question scores; PG uses
  100/0. Partial credit is preserved. All grading is audited.
- Submitted answers are immutable; repeated submission is idempotent. Answer
  references and choice keys stay hidden until the final grade is available.

Runtime
- Migration 068 adds essay type, reference answers, exam question kind,
  manual review fields and text in live answer events. Additive only; no
  existing questions or historical snapshots are rewritten.
- scripts/question_pdf/server.py runs as www through projectpintar-pdf.service.
  PHP sends PDF bytes to a Unix socket, never a network/external AI service.
  No PHP process-execution functions were enabled. PyMuPDF comes from the
  existing system python3-fitz installation (/usr/bin/python3).
- Unit template: scripts/question_pdf/projectpintar-pdf.service
  Installed: /etc/systemd/system/projectpintar-pdf.service
  Socket: /tmp/projectpintar-pdf/worker.sock (www:www, 0660)
  Directory recreated at boot by /etc/tmpfiles.d/projectpintar-pdf.conf.
- Parser child limits: 512 MiB address space, 25/30 CPU seconds, 35s wall
  timeout. Service restricts network family to AF_UNIX and uses a read-only
  system mount, NoNewPrivileges and 700 MiB memory maximum.

Validation
- python3 scripts/question_pdf/test_parser.py (MTK and Inggris fixtures)
- php scripts/question_pdf/test_import_validation.php (running Unix worker +
  real bank validation; catalog stub only, no DB/media writes)
- php scripts/test-import075.php (44 checks)
- php scripts/test-practice-scoring.php
- php scripts/test-practice-read-access.php (83 checks)
- test_integration.php and test_course.php require the CI bootstrap on
  study_qa_monitor_sso039, never production. Integration test creates an
  isolated QA learner and stores fixture IDs in /tmp/study-pdf-qa.json.
- verify_browser.mjs: 27 responsive routes, 1440/390/320 widths, authenticated
  PDF upload, download byte size, previews/images, essay autosave/reload,
  native no-JS submission, manual grading and final weighted result.
- verify_edges.mjs: type filter, course authoring, availability and admin gate.
- cleanup_qa.php removes only the dedicated QA fixture and its media after CI
  bootstraps the isolated QA database. Never disables foreign keys.
- Existing test-practice-transactions.php uses an outdated isolated mock and
  fails the save baseline on BOTH the untouched pre-change model and this
  version. Real-database integration checks cover saves, grading, repeated
  submit/review, invalid input and revision conflicts.
- Production runtime was probed as www with production DB credentials:
  parsed 32 questions/5 images, converted/read/deleted a temporary PNG,
  migration 68 confirmed, origin landing returned HTTP 200.
- No sample questions were published into the production bank.

Pancasila PDF compatibility (2026-11-19)
- Question, answer-key, numbered Pembahasan and source-note sections are
  parsed separately. Repeated real keys still block import; explanations
  never supply missing keys. Entire reference answers are retained.
- PDF PG supports 3 or 4 distinct options with one existing answer key.
  Three-option bank questions work in exams, independent and guest practice.
  Existing option IDs remain stable on edit; option-count changes require
  creating a new question, as do question-type changes.
- Pilihan Ganda Kompleks / Benar-Salah and Isian Singkat are explicitly
  converted to manual essay responses, NOT automatically graded as one choice.
  Original alternatives / statement tables, reference keys and explanation
  text are preserved. Both per-row and preview-wide notices explain review.
- Pictures are grouped by owning option before vector fragments are merged.
  The Pancasila source yields 40 questions, 40 explanations, 17 illustrations
  and 2 rendered true/false tables: 20 three-option PG + 20 written responses.
- test_parser.py: 11 tests including real duplicates, missing keys despite
  explanations, intact multi-answer references and option-image placement.
- test_import_validation.php: MTK, Inggris, Sains and Pancasila through the
  running socket service and Bank_model validation, without persistence.
- test_pancasila_integration.php: isolated QA DB only. Real import/commit,
  three-option edits, mixed exam/manual review, shuffled independent practice,
  guest grading and invalid fourth-choice rejection; cleans its fixtures.
