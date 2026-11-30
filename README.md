# MiniMart POS (paket tahap 1–5)

Proyek POS offline-first untuk minimarket. UI berbasis HTML/CSS/JS dan dapat dibungkus menjadi APK Android dengan Capacitor melalui GitHub Actions.

## Fitur yang ada dalam paket
- **Tahap 1 — Kasir:** pencarian/scan barcode (scanner USB/Bluetooth yang bertindak sebagai keyboard), keranjang, qty, diskon persentase, metode pembayaran, uang diterima/kembalian, print dialog struk.
- **Tahap 2 — Inventori:** CRUD produk, barcode, kategori, harga modal/jual, stok dan batas minimum, CSV produk, catatan stok masuk dan supplier.
- **Tahap 3 — Laporan:** transaksi, omzet harian dan keseluruhan, estimasi laba kotor, stok rendah, export CSV.
- **Tahap 4 — Pengguna:** profil kasir/admin lokal dan PIN sederhana. Ini hanya kontrol lokal; bukan keamanan server. Jangan gunakan untuk mengamankan data sensitif.
- **Tahap 5 — Backup dan persiapan online:** export/import JSON, konfigurasi Firebase dapat disimpan, namun sinkronisasi cloud belum diaktifkan. Online multi-device memerlukan implementasi backend dan rules serta pengujian terpisah.

## Upload ke GitHub
1. Extract ZIP.
2. Upload semua isi folder proyek ke repository GitHub, termasuk `.github/workflows/build-apk.yml`.
3. Repository menggunakan branch `main` (atau `master`).
4. Tab Actions → Build MiniMart Android APK. Jika push ke branch main/master, workflow berjalan otomatis.
5. Setelah sukses, buka run → Artifacts → download `MiniMart-POS-debug-APK`, extract ZIP artifact, install APK di perangkat Android.

## Penggunaan awal
- Produk sampel tersedia untuk demo; edit/hapus dan tambahkan data asli.
- PIN admin sampel: `1234` (demo). Ganti / jangan gunakan PIN ini untuk operasional nyata.
- Simpan backup JSON secara berkala. Local storage tidak setara database server dan dapat terhapus saat data aplikasi dibersihkan.
- Scanner barcode keyboard-wedge dapat digunakan pada kolom barcode dengan Enter di akhir scan.
- Cetak struk memakai print dialog browser/WebView. Uji kompatibilitas printer dan Android yang digunakan.

## Catatan operasional & keamanan
Paket ini adalah baseline yang dapat diuji, belum merupakan sistem produksi terverifikasi. Uji transaksi, pemulihan backup, stok, printer, keamanan, dan APK pada perangkat sebelum digunakan untuk transaksi nyata. PIN/role disimpan di perangkat dan tidak memberikan keamanan kuat. Laba adalah estimasi berdasarkan harga modal yang tercatat, bukan sistem akuntansi. Cloud sync, login server, QRIS dinamis, integrasi printer ESC/POS, audit trail, serta multi-terminal belum diimplementasikan.
