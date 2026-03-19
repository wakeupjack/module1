# Analisis Tingkat Penyelesaian Kursus Berdasarkan Format Konten 📊

Sebuah proyek analisis data deskriptif menggunakan Python untuk mengevaluasi efektivitas format konten pembelajaran *online* (Video, Teks, Campuran) terhadap tingkat penyelesaian (*completion rate*) khusus pada demografi pelajar (*Student*).

Proyek ini disusun untuk pemenuhan **TUGAS 1 - Studi Kasus Dataset**.

## 🎯 Tujuan Analisis
Fokus utama dari repositori ini adalah untuk menjawab pertanyaan bisnis berikut:
> "Format konten (*content_type_preference*) mana yang paling efektif dalam menghasilkan tingkat penyelesaian (*completion_rate_percent*) tertinggi bagi pengguna platform dengan peran Pelajar (*Student*)?"

Wawasan dari analisis ini dapat membantu *content creator* maupun pengembang platform edukasi dalam merancang silabus yang mampu meminimalisir tingkat putus kursus (*drop-out rate*).

## 📂 Dataset
Data yang digunakan dalam proyek ini adalah **Online Learning Platform Usage Dataset** yang bersumber dari Kaggle.
* **Sumber:** [Kaggle - Online Learning Platform Usage Dataset](https://www.kaggle.com/datasets/prince7489/online-learning-platform-usage-dataset)
* **Atribut Utama yang Dianalisis:**
  * `role`: Digunakan untuk memfilter populasi menjadi `Student`.
  * `content_type_preference`: Kategori format materi (Video, Text, Mixed).
  * `completion_rate_percent`: Metrik efektivitas penyelesaian kursus (0-100%).

## 🛠️ Teknologi yang Digunakan
* **Bahasa Pemrograman:** Python 3.x
* **Library:** * `pandas` (Manipulasi dan agregasi data)
  * `matplotlib` (Visualisasi data)

## 🚀 Cara Menjalankan Proyek Lokal
1. *Clone* repositori ini ke komputer lokalmu:
   ```bash
   git clone [https://github.com/username-kamu/nama-repo-kamu.git](https://github.com/username-kamu/nama-repo-kamu.git)