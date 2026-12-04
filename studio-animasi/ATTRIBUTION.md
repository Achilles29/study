# Atribusi dan sumber

- Pijar, Cipta, Tegar, Rukun, Waskita: identitas dan gambar acuan Project Pintar
  yang sudah tersedia di `assets/branding/profil/`. Sifat dan kutipan resmi dari
  `application/helpers/branding_helper.php`.
- Geometri 3D, Bima, Nara, set Rumah Pintar, gerakan dan komposisi musik dibuat
  untuk studio ini. Modelnya dibuat lewat kode, tidak diunduh dari katalog model.
- Three.js 0.187.0: MIT. Lisensi ada di `assets/three-LICENSE.txt`.
- Mediabunny 1.66.2 dan encoder AAC 1.66.2: salinan lisensi paket disertakan pada
  `assets/mediabunny-LICENSE.txt` dan `assets/mediabunny-aac-encoder-LICENSE.txt`.
- Dialog edisi 02: suara sintetis Microsoft Edge Indonesia `id-ID-ArdiNeural` dan `id-ID-GadisNeural`, diperoleh melalui [edge-tts](https://github.com/rany2/edge-tts), client komunitas berlisensi LGPL-3.0. Client tidak didistribusikan di bundle web. Ini bukan model offline; rekaman hasil disimpan sebagai WAV. Tidak mengubah pitch atau meniru suara orang tertentu. Manifest provenance dan hash: `../docs/studio-animasi/revision-2/voice-manifest.json`. Lisensi client tidak memberikan lisensi terpisah atas layanan Microsoft; penggunaan layanan mengikuti ketentuan penyedianya.
- Piper `id_ID-news_tts-medium` hanya digunakan pada pilot pertama yang kini diarsipkan. Rekaman Piper tidak dirujuk oleh episode edisi 02.
- Eksperimen Supertonic 3 berada di direktori sementara di luar web. Model tidak dibundel atau dipakai untuk episode publik: sample code MIT, bobot OpenRAIL-M. Model/source resmi telah diarsipkan.
- Pola timeline dan ekspor mengacu pada pengalaman studio `semesta`, tetapi
  tidak ada file proyek `semesta` yang diubah atau ketergantungan runtime ke sana.

Dokumentasi teknis yang diperiksa: [Three.js animation system](https://threejs.org/manual/pages/animation-system.html),
[Mediabunny writing media](https://mediabunny.dev/guide/writing-media-files),
[Mediabunny media sources](https://mediabunny.dev/guide/media-sources).

## Tambahan edisi 03

- Dialog percakapan baru: Edge TTS Ardi/Gadis, rekaman lokal tanpa perubahan pitch; provenance, penanda kata, dan pengukuran di `../docs/studio-animasi/revision-3/voice-manifest.json`.
- HDR **Kloofendal 48d Partly Cloudy (Pure Sky)**, Greg Zaal / Jarod Guest, [Poly Haven](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky), CC0. Disimpan sebagai `assets/environment/sky-1k.hdr`; hash diverifikasi terhadap API penyedia.
- `three-gpu-pathtracer` 0.0.28, `three-mesh-bvh` 0.9.17, `xatlas-web` 0.1.0: salinan lisensi paket ada di direktori `assets/`. WebGLPathTracer dipakai khusus foto, bukan video. [API versi yang dipakai](https://github.com/gkjohnson/three-gpu-pathtracer/blob/9f5b910d5c19e9d0dd9bd200097eec9893f208c7/src/core/WebGLPathTracer.js).
- [Three.js PerspectiveCamera](https://threejs.org/docs/pages/PerspectiveCamera.html): focal length memakai film gauge 35 mm.
