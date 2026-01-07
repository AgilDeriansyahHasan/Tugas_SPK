import tkinter as tk
from tkinter import ttk
import numpy as np

# =========================
# DATA MASTER
# =========================
alternatif = ["A1", "A2", "A3", "A4", "A5"]
kriteria = ["Kepadatan Penduduk", "Aksesibilitas", "Biaya Sewa", "Keramaian", "Persaingan"]

data = np.array([
    [4, 5, 3, 4, 2],  # A1
    [5, 4, 2, 5, 3],  # A2
    [3, 3, 4, 3, 4],  # A3
    [4, 4, 3, 5, 2],  # A4
    [2, 3, 5, 2, 5]   # A5
])

bobot = [0.25, 0.20, 0.15, 0.25, 0.15]
tipe = ["Benefit", "Benefit", "Cost", "Benefit", "Cost"]

# =========================
# SAW
# =========================
norm = data.astype(float).copy()
for j in range(len(kriteria)):
    if tipe[j] == "Benefit":
        norm[:, j] = norm[:, j] / norm[:, j].max()
    else:
        norm[:, j] = norm[:, j].min() / norm[:, j]

nilai_saw = (norm * bobot).sum(axis=1)

# =========================
# WP
# =========================
wp_data = data.astype(float).copy()
for j in range(len(kriteria)):
    if tipe[j] == "Cost":
        wp_data[:, j] = 1 / wp_data[:, j]

nilai_wp = np.prod(wp_data ** bobot, axis=1)

# =========================
# RANKING
# =========================
ranking_saw = sorted(zip(alternatif, nilai_saw), key=lambda x: x[1], reverse=True)
ranking_wp = sorted(zip(alternatif, nilai_wp), key=lambda x: x[1], reverse=True)

# =========================
# UI
# =========================
root = tk.Tk()
root.title("SPK Pemilihan Lokasi Cabang")
root.geometry("1100x600")

style = ttk.Style()
style.theme_use("default")
style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
style.configure("Treeview", font=("Segoe UI", 10), rowheight=26)

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=10, pady=10)

tab_data = ttk.Frame(notebook)
tab_kriteria = ttk.Frame(notebook)
tab_bobot = ttk.Frame(notebook)
tab_saw = ttk.Frame(notebook)
tab_wp = ttk.Frame(notebook)
tab_ranking = ttk.Frame(notebook)

notebook.add(tab_data, text="Data Awal")
notebook.add(tab_kriteria, text="Kriteria (Benefit/Cost)")
notebook.add(tab_bobot, text="Bobot Kriteria")
notebook.add(tab_saw, text="Metode SAW")
notebook.add(tab_wp, text="Metode WP")
notebook.add(tab_ranking, text="Ranking")

# =========================
# FUNGSI TABEL
# =========================
def buat_tabel(parent, judul, kolom, isi):
    frame = tk.Frame(parent)
    frame.pack(fill="both", expand=True, padx=15, pady=15)

    label = tk.Label(frame, text=judul, font=("Segoe UI", 13, "bold"))
    label.pack(anchor="w", pady=(0,10))

    tree = ttk.Treeview(frame, columns=kolom, show="headings", height=12)

    for col in kolom:
        tree.heading(col, text=col)
        tree.column(col, anchor="center", width=180)

    for row in isi:
        tree.insert("", "end", values=row)

    tree.pack(fill="both", expand=True)


# =========================
# TAB DATA AWAL
# =========================
kolom_data = ["Alternatif"] + kriteria
isi_data = []
for i in range(len(alternatif)):
    isi_data.append([alternatif[i]] + list(data[i]))

buat_tabel(tab_data, "Data Nilai Alternatif Lokasi Cabang", kolom_data, isi_data)


# =========================
# TAB KRITERIA
# =========================
kolom_kriteria = ["Kode", "Nama Kriteria", "Tipe"]
isi_kriteria = []
for i in range(len(kriteria)):
    isi_kriteria.append([f"C{i+1}", kriteria[i], tipe[i]])

buat_tabel(tab_kriteria, "Kriteria dan Jenis (Benefit / Cost)", kolom_kriteria, isi_kriteria)


# =========================
# TAB BOBOT
# =========================
kolom_bobot = ["Kode", "Nama Kriteria", "Bobot"]
isi_bobot = []
for i in range(len(kriteria)):
    isi_bobot.append([f"C{i+1}", kriteria[i], bobot[i]])

buat_tabel(tab_bobot, "Bobot Setiap Kriteria", kolom_bobot, isi_bobot)


# =========================
# TAB SAW
# =========================
kolom_saw = ["Alternatif"] + kriteria + ["Nilai SAW"]
isi_saw = []
for i in range(len(alternatif)):
    isi_saw.append([alternatif[i]] + list(data[i]) + [round(nilai_saw[i], 4)])

buat_tabel(tab_saw, "Hasil Perhitungan Metode SAW", kolom_saw, isi_saw)

label_saw = tk.Label(tab_saw, text=f"Rekomendasi Terbaik (SAW): {ranking_saw[0][0]}",
                     font=("Segoe UI", 11, "bold"), fg="#2563eb")
label_saw.pack(anchor="w", padx=20, pady=5)


# =========================
# TAB WP
# =========================
kolom_wp = ["Alternatif"] + kriteria + ["Nilai WP"]
isi_wp = []
for i in range(len(alternatif)):
    isi_wp.append([alternatif[i]] + list(data[i]) + [round(nilai_wp[i], 4)])

buat_tabel(tab_wp, "Hasil Perhitungan Metode WP", kolom_wp, isi_wp)

label_wp = tk.Label(tab_wp, text=f"Rekomendasi Terbaik (WP): {ranking_wp[0][0]}",
                    font=("Segoe UI", 11, "bold"), fg="#16a34a")
label_wp.pack(anchor="w", padx=20, pady=5)


# =========================
# TAB RANKING
# =========================
kolom_rank = ["Peringkat", "Alternatif", "Nilai SAW", "Nilai WP"]
isi_rank = []
for i in range(len(ranking_saw)):
    isi_rank.append([i+1, ranking_saw[i][0], round(ranking_saw[i][1],4), round(ranking_wp[i][1],4)])

buat_tabel(tab_ranking, "Hasil Perangkingan Lokasi Cabang", kolom_rank, isi_rank)


root.mainloop()
