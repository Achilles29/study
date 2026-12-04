#!/usr/bin/env python3
"""Export the unreviewed data and pictogram draft for checking."""
from pathlib import Path
import draft_math_sd2_equal_groups as exporter

exporter.FOLDER = (Path(__file__).resolve().parents[1] / 'docs/kurikulum/kelas-02-sd/bank-soal/matematika'
                   / '08-data-dan-diagram-gambar')
exporter.main()
