import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats
 
JUMLAH_RESPONDEN = 60
N_TRANSAKSI_PER_RESPONDEN = 5
TOTAL_TRANSAKSI = 300
TOTAL_BERHASIL = 223
P_SUKSES = TOTAL_BERHASIL / TOTAL_TRANSAKSI   

def analisis_qris_enhanced():
    # Data frekuensi sesuai Tabel 2.2 laporan (0:2, 1:2, 2:6, 3:11, 4:19, 5:20)
    data_hasil = [0]*2 + [1]*2 + [2]*6 + [3]*11 + [4]*19 + [5]*20

    df = pd.DataFrame(data_hasil, columns=['Jumlah Transaksi Berhasil (X)'])
 
    rata_rata = df['Jumlah Transaksi Berhasil (X)'].mean()
    variansi = df['Jumlah Transaksi Berhasil (X)'].var()      
    std_dev = df['Jumlah Transaksi Berhasil (X)'].std()        
    total_ruang_sampel = 2 ** N_TRANSAKSI_PER_RESPONDEN        
 
    df['Z_Score'] = stats.zscore(df['Jumlah Transaksi Berhasil (X)'], ddof=1)
    df['Is_Anomaly'] = df['Z_Score'].abs() > 2

    anomalies = df[df['Is_Anomaly'] == True]
    num_anomalies = len(anomalies)

    print(f"Mean: {rata_rata:.6f}")
    print(f"Variance: {variansi:.6f}")
    print(f"Std Dev: {std_dev:.6f}")
    print(f"Peluang Sukses (p): {P_SUKSES:.4f} ({TOTAL_BERHASIL}/{TOTAL_TRANSAKSI})")
    print(f"Anomalies detected (|Z| > 2): {num_anomalies}")
    print(f"Total Ruang Sampel n(S): {total_ruang_sampel}")
    print("Jumlah Transaksi Berhasil (X)")
    print(df['Jumlah Transaksi Berhasil (X)'].value_counts().sort_index())
 
    plt.figure(figsize=(7, 4))
    counts = df['Jumlah Transaksi Berhasil (X)'].value_counts().sort_index()
    bars = plt.bar(counts.index, counts.values, color='skyblue', edgecolor='black', alpha=0.7, label='Frekuensi Data Empiris')

    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 0.3, int(yval), ha='center', va='bottom')
 
    anomali_x = [x for x in [0, 1] if x in counts.index]
    anomali_y = [counts[x] for x in anomali_x]
    plt.bar(anomali_x, anomali_y, color='red', edgecolor='black', label='Anomali / Terkendala Berat (X ≤ 1)')

    plt.title(f'Distribusi Keberhasilan Transaksi QRIS ({JUMLAH_RESPONDEN} Responden)')
    plt.xlabel('Jumlah Transaksi Berhasil Langsung (X)')
    plt.ylabel('Frekuensi (Jumlah Responden)')
    plt.xticks(range(6))
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.legend()

    plt.tight_layout()
    plt.savefig('distribusi_qris.png')
    plt.show()

    return df

df_result = analisis_qris_enhanced()