#!/usr/bin/env python3
"""List core and enrichment class 2–12 curriculum materials and review state."""

import csv
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CURRICULUM = ROOT / "docs/kurikulum"
EXCLUDED = ("pendidikan-agama-", "pendidikan-kepercayaan-")

def slug(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", text))

def topic_lines(document):
    content = document.read_text(encoding="utf-8")
    for semester, block in re.findall(r"## Semester ([12])\n(.*?)(?=\n## |\Z)", content, re.S):
        for number, title in re.findall(r"^(\d+)\. \*\*(.*?)\.\*\*", block, re.M):
            yield int(semester), int(number), title

def main():
    entries = []
    tracks = [("inti", CURRICULUM)] + [(folder.name, folder) for folder in sorted(CURRICULUM.glob("pengayaan-*")) if folder.is_dir()]
    core_count = 0
    for track, track_root in tracks:
        for grade in sorted(track_root.glob("kelas-*")):
            if grade.name == "kelas-01-sd":
                continue
            for document in sorted(grade.glob("*.md")):
                if document.stem == "muatan-lokal" or document.stem.startswith(EXCLUDED):
                    continue
                topics = list(topic_lines(document))
                if len(topics) != 8:
                    raise ValueError(f"Expected eight materials in {document}, got {len(topics)}")
                indices = [number if number > 4 else (semester - 1) * 4 + number for semester, number, _ in topics]
                if sorted(indices) != list(range(1, 9)):
                    raise ValueError(f"Invalid semester numbering in {document}: {indices}")
                for (semester, _, title), index in zip(topics, indices):
                    folder = grade / "bank-soal" / document.stem / f"{index:02d}-{slug(title)}"
                    # A reviewed material can choose a shorter folder slug while preserving its ordinal.
                    candidates = list((grade / "bank-soal" / document.stem).glob(f"{index:02d}-*/review.json"))
                    if len(candidates) > 1:
                        raise ValueError(f"Several reviewed folders for {grade.name}/{document.stem}/{index}")
                    if candidates:
                        folder = candidates[0].parent
                    review = json.loads((folder / "review.json").read_text(encoding="utf-8")) if (folder / "review.json").is_file() else {}
                    imported_status = review.get("import", {}).get("status")
                    status = "aktif" if imported_status == "published" else "diimpor_draf" if imported_status == "draft" else "siap_impor" if review.get("status") == "siap_impor" else "belum_dibuat"
                    entries.append([track, grade.name, document.stem, semester, index, title, status, str(folder.relative_to(ROOT))])
                    if track == "inti":
                        core_count += 1
    if core_count != 1488:
        raise ValueError(f"Expected 1488 core materials, got {core_count}")
    destination = CURRICULUM / "bank-soal-progres.csv"
    with destination.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["jalur", "kelas", "mapel", "semester", "nomor_materi", "materi", "status", "folder"])
        writer.writerows(entries)
    by_track = Counter(item[0] for item in entries)
    by_grade = Counter(item[1] for item in entries)
    by_status = Counter(item[6] for item in entries)
    print(json.dumps({"materi": len(entries), "soal_target": len(entries) * 100, "per_jalur": dict(by_track), "per_kelas": dict(by_grade), "status": dict(by_status)}, ensure_ascii=False))

if __name__ == "__main__":
    main()
