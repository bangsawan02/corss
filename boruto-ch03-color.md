# Boruto: Two Blue Vortex — Bab 03 (Versi Berwarna AI)

Chapter 03 diwarnai otomatis memakai AI di Google Colab. Garis tinta, panel, dan teks balon asli tetap dipertahankan di resolusi penuh — yang ditambahkan hanya warnanya.

| Keterangan | Detail |
|---|---|
| Judul | Boruto: Two Blue Vortex |
| Bab | 03 |
| Jumlah gambar | 13 strip (format sumber; 25 file gambar digabung menjadi 13 strip) |
| Sumber halaman asli | Komiku — https://komiku.org/boruto-two-blue-vortex-chapter-03/ |
| Versi ini | Pewarnaan otomatis — qweasdd/manga-colorization-v2 (ONNX) di Google Colab GPU T4 |
| Ukuran gambar | lebar 1600 px (HD, upscale 2x); tinggi mengikuti strip asli (umumnya 8192 px) |
| Bagian berwarna asli | h01 (cover + halaman pembuka berwarna), h07 (header kredit), serta banner/logo berwarna — dipertahankan apa adanya |

> **Catatan:** Sumber chapter ini berbentuk 13 gambar strip panjang, bukan halaman terpisah. Setiap "halaman" di bawah adalah satu strip sesuai sumber, jadi pembaca cukup scroll. Warna adalah hasil prediksi AI dan bisa berbeda dari versi resmi/canon; teks balon dan narasi tetap teks asli.
>
> Copyright Boruto: Two Blue Vortex © Masashi Kishimoto / Mikio Ikemoto / Shueisha. Pewarnaan ini dibuat untuk keperluan pribadi/fan.

## Daftar Isi

[Halaman 1](#halaman-1) · [Halaman 2](#halaman-2) · [Halaman 3](#halaman-3) · [Halaman 4](#halaman-4) · [Halaman 5](#halaman-5) · [Halaman 6](#halaman-6) · [Halaman 7](#halaman-7) · [Halaman 8](#halaman-8) · [Halaman 9](#halaman-9) · [Halaman 10](#halaman-10) · [Halaman 11](#halaman-11) · [Halaman 12](#halaman-12) · [Halaman 13](#halaman-13)

## Halaman-Halaman (Versi Berwarna)

## Halaman 1

![Halaman 1 berwarna](boruto-ch03-color/h01.jpg)

[Kembali ke Daftar Isi](#daftar-isi)

## Halaman 2

![Halaman 2 berwarna](boruto-ch03-color/h02.jpg)

[Kembali ke Daftar Isi](#daftar-isi)

## Halaman 3

![Halaman 3 berwarna](boruto-ch03-color/h03.jpg)

[Kembali ke Daftar Isi](#daftar-isi)

## Halaman 4

![Halaman 4 berwarna](boruto-ch03-color/h04.jpg)

[Kembali ke Daftar Isi](#daftar-isi)

## Halaman 5

![Halaman 5 berwarna](boruto-ch03-color/h05.jpg)

[Kembali ke Daftar Isi](#daftar-isi)

## Halaman 6

![Halaman 6 berwarna](boruto-ch03-color/h06.jpg)

[Kembali ke Daftar Isi](#daftar-isi)

## Halaman 7

![Halaman 7 berwarna](boruto-ch03-color/h07.jpg)

[Kembali ke Daftar Isi](#daftar-isi)

## Halaman 8

![Halaman 8 berwarna](boruto-ch03-color/h08.jpg)

[Kembali ke Daftar Isi](#daftar-isi)

## Halaman 9

![Halaman 9 berwarna](boruto-ch03-color/h09.jpg)

[Kembali ke Daftar Isi](#daftar-isi)

## Halaman 10

![Halaman 10 berwarna](boruto-ch03-color/h10.jpg)

[Kembali ke Daftar Isi](#daftar-isi)

## Halaman 11

![Halaman 11 berwarna](boruto-ch03-color/h11.jpg)

[Kembali ke Daftar Isi](#daftar-isi)

## Halaman 12

![Halaman 12 berwarna](boruto-ch03-color/h12.jpg)

[Kembali ke Daftar Isi](#daftar-isi)

## Halaman 13

![Halaman 13 berwarna](boruto-ch03-color/h13.jpg)

[Kembali ke Daftar Isi](#daftar-isi)

## Tentang Versi Berwarna Ini

- **Model:** qweasdd/manga-colorization-v2 (generator ONNX fp16; Hugging Face: Faridzar/manga-colorization-v2-onnx)
- **Runtime:** Google Colab GPU T4, onnxruntime-gpu
- **Penggabungan sumber:** file `1_part1` + `1_part2` … `12_part1` + `12_part2` digabung vertikal menjadi strip h01–h12; file 13 menjadi h13
- **Teknik:** warna diprediksi pada rasio asli (lebar 512 px, tinggi menyesuaikan), lalu luminansi garis/teks asli ditempel kembali di resolusi penuh (ink retention); bagian yang sudah berwarna di sumber dipertahankan piksel-per-piksel
- **HD:** di-upscale 2x memakai Real-ESRGAN anime (lebar 800 → 1600 px) agar garis dan teks lebih tajam saat di-zoom
- **Catatan:** warna karakter adalah prediksi AI, bukan warna canon resmi; kulit cenderung warm/kekuningan
- **Bab lain:** Bab 01 dan 02 ada di boruto-ch01-color.md dan boruto-ch02-color.md

---

*Dibuat otomatis dengan AI di Google Colab (GPU T4).*
