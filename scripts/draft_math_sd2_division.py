#!/usr/bin/env python3
"""Export the unreviewed sharing draft for checking, without importing."""
from pathlib import Path
import draft_math_sd2_equal_groups as exporter

exporter.FOLDER = (Path(__file__).resolve().parents[1] / 'docs/kurikulum/kelas-02-sd/bank-soal/matematika'
                   / '04-pembagian-sebagai-berbagi-sama-banyak')
exporter.main()
