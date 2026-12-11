# Daftar Rujukan Panduan Kalasuara

Pembaca dan peneliti bisa memakai daftar ini untuk menemukan sumber yang
dikutip dalam panduan Kalasuara berbahasa Indonesia dan Inggris. Setiap baris
memasangkan satu panduan dengan satu rujukan. URL yang sama bisa muncul di
beberapa panduan atau versi bahasa.

[Baca Panduan Kalasuara](https://kalasuara.com/id/panduan/) ·
[CSV sumber di Kalasuara](https://kalasuara.com/assets/data/rujukan-panduan-kalasuara.csv)

## Struktur data

| Kolom | Isi |
|---|---|
| `bahasa` | Bahasa panduan, yaitu `id` atau `en`. |
| `panduan` | Judul halaman panduan. |
| `url_panduan` | URL kanonis panduan. |
| `label_rujukan` | Teks tautan yang terlihat oleh pembaca di panduan. |
| `url_rujukan` | URL eksternal, termasuk fragmen dokumen bila dicantumkan. |
| `domain` | Nama host rujukan. |

CSV memakai UTF-8 dengan penanda BOM agar aksara Indonesia terbaca di
aplikasi *spreadsheet*. Saat mengutip data, cantumkan nama
*Daftar Rujukan Panduan Kalasuara* dan tanggal versi yang digunakan.
Ketentuan pemilik masing-masing dokumen tetap berlaku.

## Versi dan pembaruan

Versi awal, 11 Desember 2026, memuat 54 rujukan untuk 22 URL panduan, dengan
sumber dari 23 domain. Untuk versi terbaru, lihat CSV di situs Kalasuara.
Perubahan antarversi tercatat di riwayat *commit* dan PR.

Setiap Senin sekitar 09.30 WIB, *workflow* mengambil CSV dari Kalasuara.
Workflow memeriksa kolom dan URL. Jika isi CSV berubah, redaksi bisa
memeriksa selisihnya di PR pada cabang khusus.
[Jadwal workflow GitHub](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

GitHub menonaktifkan jadwal pada repo publik setelah 60 hari tanpa aktivitas
repo. Periksa tab Actions untuk mengaktifkan kembali jadwal bila diperlukan.
[Mengaktifkan kembali workflow](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows)

## Menyiapkan repositori

Salin isi paket ke akar repositori khusus data. Setelah pemilik menyetujui
akun tujuan dan ketentuan penggunaan ulang data, aktifkan GitHub Actions
dan beri workflow izin membuat PR. Periksa salinan lokal dengan
`python3 sync.py --check`, lalu jalankan workflow sekali secara manual
untuk mengecek akses dan log. Jika cabang bot berkonflik dengan cabang utama,
workflow berhenti sebelum mengirim perubahan. Selesaikan konflik di cabang
bot, lalu jalankan kembali.
[Pengaturan GitHub Actions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository)
