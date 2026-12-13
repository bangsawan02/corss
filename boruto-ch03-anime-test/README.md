# Tes Animasi AI Bab 03 - SVD-XT di Colab T4

Sampel: satu panel Bab 03 (close-up wajah) digerakkan dengan AI image-to-video.

## Model yang dipakai
- **Stable Video Diffusion XT** ('stabilityai/stable-video-diffusion-img2vid-xt'), varian **fp16**
- Ukuran unduhan fp16: **4,51 GB** (image_encoder 1,26 GB + unet 3,05 GB + vae 0,20 GB), waktu unduh script **53,5 detik**
- Render: 25 frame, 1024x576, 7 fps, 25 step - **387 detik** di Tesla T4 (Colab gratis)
- Output: 'panelA_face_svdxt.mp4' (25 frame, 0,74 MB) + 'panelA_sheet.jpg' (frame 1/7/13/19/25)

## Hasil pengamatan
- Frame pertama masih setia ke gambar asli; frame berikutnya bergerak halus (kedipan/pergeseran wajah)
- Teks balon **meleleh menjadi coretan** mulai frame 7 ke atas, wajah dan warna ikut bergeser - jadi tidak cocok untuk panel berdialog bila teks harus tetap utuh
- Render 6,5 menit untuk satu klip 3,6 detik berarti animasi AI penuh satu chapter tidak realistis di T4 gratis

## Perbandingan kandidat (ukuran unduhan fp16)
| Model | Unduhan | Catatan |
|---|---|---|
| SVD-XT (dipakai di tes ini) | 4,51 GB | True image-to-video, tanpa text encoder; render lambat, teks meleleh |
| AnimateDiff (SD1.5 + adapter v1-5-3) | sekitar 4 GB | Render lebih cepat, tapi menggambar ulang panel dari prompt |
| CogVideoX-2b | 13,78 GB repo | Text encoder T5 raksasa; unduhan lama, sesi sebelumnya mati di tengah unduh |
| I2VGen-XL | sekitar 5 GB | Kualitas gerak di bawah SVD |

## Kesimpulan
Untuk video satu chapter, motion comic (panel di-crop + zoom/pan FFmpeg) jauh lebih cepat dan teks tetap 100% utuh. Animasi AI hanya masuk akal untuk sedikit panel pilihan, itupun dengan settings gerak rendah.

---

## Scene animasi (motion comic) - `ch03_scene3.mp4`

Video adegan 12,2 detik dari halaman HD Bab 3, 1280x720 @ 24 fps, 292 frame, 6,2 MB (H.264 crf 21).

| Shot | Durasi | Isi |
|---|---|---|
| 1 | 3,2 s | Kawaki berdiri, wide shot + slow push-in |
| 2 | 1,8 s | Panel "INI ADALAH PERINGATAN TERAKHIR" (teks utuh) |
| 3 | 2,7 s | Klip aksi AI (SVD-XT) + white flash |
| 4 | 3,2 s | Close-up Boruto + bubble "COBA SAJA... / JANGAN MEMBUATKU TERTAWA BORUTO..." |
| 5 | 1,4 s | End card + fade out |

Catatan: teks bubble tidak dianimasikan AI (hanya crop/zoom kamera) supaya tetap tajam dan terbaca.
Klip aksi memakai SVD-XT fp16 (25 frame, motion bucket 110), crop karakter tanpa teks.

Kontak sheet: `ch03_scene3_sheet.jpg`
