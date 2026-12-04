# Revisi akhir soal sulit PJOK kelas 1

1. Sumber `02-sulit.txt` sampai `08-sulit.txt` berisi 40 butir per materi, ditulis individual dengan enam bidang: soal, jawaban, tiga pengecoh, pembahasan. Penanda gambar dipasang pada lima butir yang mempertahankan ilustrasi relevan.
2. `prepare.py` membandingkan fingerprint/versi dan hash berkas, menyiapkan CSV usulan di direktori kerja privat, mengacak posisi kunci serta menyimpan cadangan sebelum revisi. Skrip menolak materi yang sudah mempunyai revisi final.
3. `apply.php check` memakai controller CLI `Revise_reviewed_pjok_hard` untuk pemeriksaan 280 versi sebelum perubahan. Mode `apply` menyimpan melalui `Bank_model.save`, mempertahankan ID soal/opsi/cakupan/gambar, memakai kontrol versi dan jurnal yang dapat dilanjutkan setelah gangguan.
4. `finalize.py` hanya menyelaraskan CSV/naskah/review setelah semua 280 native readback berhasil. `audit_reconciliation.py` membandingkan ulang seluruh 2.400 soal pada tiga mapel kelas 1 dengan snapshot terkini.
5. Proses ini sudah selesai. Jangan menjalankan ulang persiapan pada paket terbit. Bukti ada pada `docs/kurikulum/kelas-01-sd/bank-soal/pjok/AUDIT-SULIT-20261117.json` dan `CURATION-HARD-20261117.json` tiap materi. Isi sebelum revisi disimpan di cadangan privat `/root/backups/sd14-reconcile-20261117/before-pjok-hard-review`.
6. Label sulit adalah tantangan penalaran Fase A pada materi PJOK, bukan silabus olimpiade nasional. Jawaban pengetahuan tidak membuktikan kemampuan gerak praktik. Pembacaan oleh pendamping dimungkinkan untuk murid yang belum membaca mandiri.
