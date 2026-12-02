# KasirKu MiniMart

Aplikasi kasir minimarket offline-first berbasis HTML/CSS/JS dan Capacitor Android.

## Fitur
- Kasir POS, barcode, keranjang, diskon, pembayaran, kembalian.
- Inventori, kategori, stok masuk, dan foto produk.
- Laporan harian/mingguan/bulanan, riwayat transaksi, ekspor CSV/JSON.
- Cetak nota melalui dialog cetak dan printer thermal Bluetooth Classic (SPP/RFCOMM).
- Ikon aplikasi dan nama APK: **KasirKu MiniMart**.

## Build APK melalui GitHub dari HP
1. Ekstrak ZIP ini.
2. Upload seluruh isi folder proyek ke repository GitHub (branch `main`).
3. Buka tab **Actions**.
4. Pilih workflow **Build KasirKu MiniMart APK**, lalu tekan **Run workflow** (atau tunggu build otomatis setelah upload).
5. Setelah hijau/sukses, buka hasil workflow dan unduh artifact **KasirKu-MiniMart-APK**.
6. Ekstrak ZIP artifact, lalu instal APK di Android.

## Pairing printer Bluetooth
1. Nyalakan printer thermal dan Bluetooth HP.
2. Buka Pengaturan Android → Bluetooth → Pair perangkat printer. PIN bawaan printer sering `0000` atau `1234`, ikuti label/manual printer.
3. Buka KasirKu → **Bluetooth Printer** → **Cari Perangkat Pairing**.
4. Pilih nama printer → **Hubungkan Printer**.
5. Setelah transaksi tersimpan, buka **Bluetooth Printer** → **Cetak Nota Terakhir via Bluetooth**.

Implementasi ini memakai Bluetooth Classic SPP/RFCOMM. Printer thermal 58mm/80mm yang menyediakan mode Bluetooth Classic biasanya cocok. Printer BLE-only, Wi-Fi, USB, atau printer dengan protokol khusus mungkin tidak cocok. Uji model printer yang sebenarnya sebelum dipakai operasional. Beberapa printer membutuhkan pengaturan lebar kertas/kode karakter khusus.

## Foto produk
Pada menu **Stok & Input Barang**, pilih foto dari kamera/galeri di kolom **Foto Produk** sebelum menyimpan barang. Foto dikecilkan otomatis agar penyimpanan perangkat tidak cepat penuh. LocalStorage tetap memiliki batas ruang; gunakan foto seperlunya.

## Catatan
- Data tersimpan lokal pada perangkat/browser. Export backup JSON secara berkala.
- PIN admin demo awal `1234`; segera ganti sebelum penggunaan.
- Lakukan pengujian transaksi, stok, backup, printer, dan hasil APK pada perangkat sebelum operasional nyata.
