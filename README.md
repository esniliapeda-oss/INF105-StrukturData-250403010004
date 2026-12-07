
# MODUL PRAKTIKUM 09
## Konstruksi Binary Tree Kustom & Algoritma Traversal (DFS & BFS)

### A. IDENTITAS MAHASISWA

- Nama       : [Esnilia Hori Peda]
- NIM        : [250403010004]
- Kelas      : [A]
- Mata Kuliah: Struktur Data
- Modul      : Praktikum 09

---

### B. HASIL PENGUJIAN PROGRAM

Pengujian dilakukan menggunakan perintah:

`python -m unittest -v test_praktikum_09.py`

Hasil pengujian:
- Test Structural Properties : OK
- Test DFS Traversals        : OK
- Test BFS Traversal         : OK
- Test Tree Reconstruction  : OK

Kesimpulan:
Seluruh pengujian berhasil dijalankan dengan hasil OK. Hal ini menunjukkan bahwa fungsi Binary Tree, DFS, BFS, dan rekonstruksi pohon berjalan sesuai dengan hasil yang diharapkan.

### C. JAWABAN PERTANYAAN ANALISIS

#### 1. Pertanyaan Analisis 1

Berdasarkan pohon yang telah dibangun, pohon tersebut bukan termasuk Full Binary Tree, Complete Binary Tree, maupun Perfect Binary Tree. Pohon tersebut juga bukan Skewed Binary Tree.

Alasannya:
- Bukan Full Binary Tree karena simpul C hanya memiliki satu anak, yaitu F.
- Bukan Complete Binary Tree karena posisi simpul pada tingkat terakhir tidak terisi secara berurutan dari kiri ke kanan.
- Bukan Perfect Binary Tree karena tidak semua simpul internal memiliki dua anak.
- Bukan Skewed Binary Tree karena pohon memiliki percabangan ke kiri dan ke kanan.

Jadi, pohon tersebut merupakan Binary Tree biasa yang tidak termasuk keempat kategori tersebut.

#### 2. Pertanyaan Analisis 2

Algoritma Post-Order Traversal (Left, Right, Node) digunakan untuk menghitung ukuran total folder atau menghapus direktori karena algoritma ini memproses anak terlebih dahulu sebelum simpul induknya.

Dalam penghitungan ukuran folder, seluruh file dan subfolder harus dihitung terlebih dahulu agar ukuran total folder dapat diperoleh dengan benar.

Begitu juga dalam penghapusan direktori, file dan subfolder harus dihapus terlebih dahulu sebelum folder induknya dihapus.

Jika menggunakan Pre-Order, simpul induk diproses terlebih dahulu sebelum anak-anaknya. Hal tersebut dapat menyebabkan penghitungan belum lengkap atau folder induk diproses sebelum isi di dalamnya selesai ditangani.

Oleh karena itu, Post-Order lebih tepat digunakan untuk kedua proses tersebut.

#### 3. Pertanyaan Analisis 3

Tidak. Sebuah Binary Tree tidak selalu dapat direkonstruksi secara unik jika hanya memiliki urutan Pre-Order dan Post-Order tanpa In-Order.

Contohnya terdapat dua pohon berbeda:

Pohon pertama:

    A
   /
  B

Pohon kedua:

    A
     \
      B

Kedua pohon tersebut memiliki urutan Pre-Order yang sama, yaitu [A, B], dan urutan Post-Order yang sama, yaitu [B, A].

Namun, posisi simpul B berbeda. Pada pohon pertama B berada di sebelah kiri, sedangkan pada pohon kedua B berada di sebelah kanan.

Jadi, urutan Pre-Order dan Post-Order saja tidak cukup untuk menentukan bentuk Binary Tree secara unik.

---

### D. KESIMPULAN

Berdasarkan praktikum yang telah dilakukan, dapat disimpulkan bahwa Binary Tree dapat dibangun menggunakan kelas TreeNode dan BinaryTree.

Algoritma DFS terdiri dari Pre-Order, In-Order, dan Post-Order, sedangkan BFS menggunakan Level-Order dengan bantuan LinkedQueue.

Selain itu, praktikum ini juga mempelajari perhitungan properti pohon, rekonstruksi Binary Tree, dan pengujian otomatis menggunakan unittest.
