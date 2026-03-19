import pandas as pd
import matplotlib.pyplot as plt

# 1. Memuat dataset
# Pastikan file 'online_learning_platform_usage_dataset.csv' berada di folder yang sama
df = pd.read_csv('online_learning_platform_usage_dataset.csv')

# 2. Filter data khusus untuk pengguna dengan Role = 'Student'
student_df = df[df['role'] == 'Student']

# 3. Menghitung rata-rata penyelesaian (Completion Rate) berdasarkan Format Konten
avg_completion = student_df.groupby('content_type_preference')['completion_rate_percent'].mean().sort_values(ascending=False)

# Menampilkan hasil di terminal/console
print("Rata-rata Tingkat Penyelesaian per Format Konten (Khusus Student):")
for index, value in avg_completion.items():
    print(f"- {index}: {value:.2f}%")

# 4. Membuat Visualisasi Grafik Batang (Bar Chart)
plt.figure(figsize=(10, 6))
# Memberikan warna berbeda untuk setiap batang
colors = ['#4C72B0', '#55A868', '#C44E52']
bars = plt.bar(avg_completion.index, avg_completion.values, color=colors)

# Konfigurasi Judul dan Label
plt.title('Rata-rata Tingkat Penyelesaian per Format Konten (Kategori: Student)', fontsize=14, fontweight='bold')
plt.xlabel('Format Konten (Content Type)', fontsize=12)
plt.ylabel('Rata-rata Tingkat Penyelesaian (%)', fontsize=12)
plt.ylim(0, 100) # Set batas sumbu Y hingga 100%

# 5. Menambahkan label angka di atas setiap batang grafik
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 1.5, f"{round(yval, 2)}%", 
             ha='center', va='bottom', fontsize=11, fontweight='bold')

plt.tight_layout()

# 6. Menyimpan grafik ke dalam file gambar untuk laporan
plt.savefig('completion_rate_chart.png')
print("\nGrafik berhasil disimpan sebagai 'completion_rate_chart.png'")

# plt.show() # Hilangkan tanda pagar (#) jika dijalankan di Jupyter Notebook untuk menampilkan gambar