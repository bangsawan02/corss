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
