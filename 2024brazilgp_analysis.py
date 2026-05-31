import fastf1
import pandas as pd
import numpy as np

fastf1.Cache.enable_cache('f1_cache')

session = fastf1.get_session(2024, 'Brazil', 'R')
session.load()

laps = session.laps
ver_laps = laps.pick_drivers('VER').pick_quicklaps().reset_index(drop=True)
nor_laps = laps.pick_drivers('NOR').pick_quicklaps().reset_index(drop=True)
all_ver = laps.pick_drivers('VER').reset_index(drop=True)
all_nor = laps.pick_drivers('NOR').reset_index(drop=True)

# Adım 5: Tam yarış verisi
print("=== BAŞLANGIÇ POZİSYONLARI ===")
print(session.results[['Abbreviation','GridPosition','Position','TeamName']].sort_values('GridPosition').to_string())

print("\n=== VER TÜM TURLARI ===")
print(all_ver[['LapNumber','Position','Compound','TyreLife','LapTime']].to_string())

print("\n=== NOR TÜM TURLARI ===")
print(all_nor[['LapNumber','Position','Compound','TyreLife','LapTime']].to_string())

# Adım 6: Pit stop detayları ve SC/VSC analizi
print("=== PIT STOP DETAYLARI ===")
pit_data = session.laps[['Driver','LapNumber','PitInTime','PitOutTime']].dropna(subset=['PitOutTime'])
pit_data = pit_data[pit_data['Driver'].isin(['VER','NOR'])]
print(pit_data.to_string())

print("\n=== SAFETY CAR / VSC MESAJLARI ===")
sc_messages = session.race_control_messages
print(sc_messages[['Time','Category','Message']].to_string())


# Adım 6: Görselleştirme
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 12))
fig.suptitle('2024 Brazil GP — VER vs NOR\nStrateji & Pozisyon Analizi', fontsize=15, fontweight='bold')

lap_times_ver = all_ver['LapTime'].dt.total_seconds()
lap_times_nor = all_nor['LapTime'].dt.total_seconds()

# --- ÜSTTE: TUR SÜRELERİ ---
ax1.plot(all_ver['LapNumber'], lap_times_ver, color='#3671C6', label='VER', linewidth=2)
ax1.plot(all_nor['LapNumber'], lap_times_nor, color='#FF8000', label='NOR', linewidth=2)

ax1.axvspan(27, 33, alpha=0.15, color='yellow', label='SC + Red Flag Bölgesi')
ax1.axvline(x=27, color='yellow', linestyle='--', linewidth=2, label='VSC (Tur 27)')
ax1.axvline(x=29, color='orange', linestyle='--', linewidth=2, label='SC (Tur 29)')
ax1.axvline(x=28, color='#FF8000', linestyle=':', linewidth=2, label='NOR Pit (Tur 28)')
ax1.axvline(x=32, color='red', linestyle='--', linewidth=2.5, label='RED FLAG (Tur 32)')
ax1.axvline(x=33, color='#3671C6', linestyle=':', linewidth=2, label='VER Pit (Tur 33 - Bedava!)')
ax1.axvline(x=39, color='orange', linestyle='-', linewidth=1.5, alpha=0.7, label='2. SC (Tur 39)')

ax1.annotate('NOR Pit\n(SC altında)', xy=(28, 115), fontsize=8, color='#FF8000',
             ha='center', fontweight='bold')
ax1.annotate('RED FLAG\nVER bedava pit!', xy=(32, 120), fontsize=8, color='red',
             ha='center', fontweight='bold')

ax1.set_ylabel('Tur Süresi (saniye)', fontsize=11)
ax1.set_title('Tur Süreleri', fontsize=12)
ax1.legend(fontsize=7, loc='upper right', ncol=2)
ax1.set_ylim(75, 135)
ax1.grid(True, alpha=0.3)
ax1.set_xlim(0, 70)

# --- ALTTA: POZİSYON ---
ax2.plot(all_ver['LapNumber'], all_ver['Position'], color='#3671C6', label='VER', linewidth=2.5)
ax2.plot(all_nor['LapNumber'], all_nor['Position'], color='#FF8000', label='NOR', linewidth=2.5)

ax2.axvspan(27, 33, alpha=0.15, color='yellow')
ax2.axvline(x=28, color='#FF8000', linestyle=':', linewidth=2)
ax2.axvline(x=32, color='red', linestyle='--', linewidth=2.5)
ax2.axvline(x=33, color='#3671C6', linestyle=':', linewidth=2)
ax2.axvline(x=39, color='orange', linestyle='-', linewidth=1.5, alpha=0.7)

# Kritik noktalar
ax2.annotate('VER 1. SIRAYA GEÇTİ', xy=(43, 1), fontsize=8, color='#3671C6',
             xytext=(50, 3), arrowprops=dict(arrowstyle='->', color='#3671C6'),
             fontweight='bold')
ax2.annotate('NOR 17. başladı\nVER de 17. başladı', xy=(1, 11), fontsize=7,
             color='gray', ha='left')

ax2.invert_yaxis()
ax2.set_yticks(range(1, 16))
ax2.set_ylabel('Pozisyon', fontsize=11)
ax2.set_xlabel('Tur Numarası', fontsize=11)
ax2.set_title('Pozisyon Değişimi — McLaren hatası burada görünüyor', fontsize=12)
ax2.legend(fontsize=9)
ax2.grid(True, alpha=0.3)
ax2.set_xlim(0, 70)

plt.tight_layout()
plt.savefig('brazil_2024_strateji.png', dpi=150, bbox_inches='tight')
plt.show()
print("✅ Grafik kaydedildi!")

# Adım 7: Düzeltilmiş grafik - doğru pit tur numaraları
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 12))
fig.suptitle('2024 Brazil GP — VER vs NOR\nMcLaren\'ın Kaybettiği Zafer: Strateji Analizi', 
             fontsize=14, fontweight='bold')

lap_times_ver = all_ver['LapTime'].dt.total_seconds()
lap_times_nor = all_nor['LapTime'].dt.total_seconds()

# --- TUR SÜRELERİ ---
ax1.plot(all_ver['LapNumber'], lap_times_ver, color='#3671C6', label='VER', linewidth=2)
ax1.plot(all_nor['LapNumber'], lap_times_nor, color='#FF8000', label='NOR', linewidth=2)

ax1.axvspan(27, 33, alpha=0.1, color='red', label='SC → Red Flag Bölgesi')
ax1.axvline(x=27, color='yellow', linestyle='--', linewidth=2, label='SC Girişi (Tur 27)')
ax1.axvline(x=28, color='#FF8000', linestyle=':', linewidth=2.5, label='NOR Pit - SC altında (Tur 28) ❌')
ax1.axvline(x=32, color='red', linestyle='--', linewidth=2.5, label='RED FLAG (Tur 32)')
ax1.axvline(x=32, color='#3671C6', linestyle=':', linewidth=2.5, label='VER Pit - Red Flag (Tur 32) ✅')
ax1.axvline(x=39, color='orange', linestyle='-', linewidth=1.5, alpha=0.6, label='2. SC (Tur 39)')

ax1.annotate('❌ NOR pit\n(SC altında\n→ pozisyon kaybı)', 
             xy=(28, 118), fontsize=8, color='#FF8000',
             ha='center', fontweight='bold',
             bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.7))
ax1.annotate('🚩 RED FLAG\nVER bedava pit!\nNOR da pit ama\nartık geç...', 
             xy=(32, 123), fontsize=8, color='red',
             ha='center', fontweight='bold',
             bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.7))

ax1.set_ylabel('Tur Süresi (saniye)', fontsize=11)
ax1.set_title('Tur Süreleri', fontsize=12)
ax1.legend(fontsize=7.5, loc='upper left', ncol=2)
ax1.set_ylim(75, 140)
ax1.grid(True, alpha=0.3)
ax1.set_xlim(0, 70)

# --- POZİSYON ---
ax2.plot(all_ver['LapNumber'], all_ver['Position'], color='#3671C6', label='VER', linewidth=2.5)
ax2.plot(all_nor['LapNumber'], all_nor['Position'], color='#FF8000', label='NOR', linewidth=2.5)

ax2.axvspan(27, 33, alpha=0.1, color='red')
ax2.axvline(x=27, color='yellow', linestyle='--', linewidth=2)
ax2.axvline(x=28, color='#FF8000', linestyle=':', linewidth=2.5)
ax2.axvline(x=32, color='red', linestyle='--', linewidth=2.5)
ax2.axvline(x=39, color='orange', linestyle='-', linewidth=1.5, alpha=0.6)

ax2.annotate('Restart sırası:\nOCO 1. | VER 2.\nGAS 3. | NOR 4.', 
             xy=(34, 3), fontsize=8, color='black',
             bbox=dict(boxstyle='round,pad=0.3', facecolor='lightyellow', alpha=0.9))
ax2.annotate('VER 1. SIRAYA\nGEÇTİ', xy=(43, 1), fontsize=8, color='#3671C6',
             xytext=(50, 2.5), arrowprops=dict(arrowstyle='->', color='#3671C6'),
             fontweight='bold')

ax2.invert_yaxis()
ax2.set_yticks(range(1, 16))
ax2.set_ylabel('Pozisyon', fontsize=11)
ax2.set_xlabel('Tur Numarası', fontsize=11)
ax2.set_title('Pozisyon Değişimi', fontsize=12)
ax2.legend(fontsize=9)
ax2.grid(True, alpha=0.3)
ax2.set_xlim(0, 70)

plt.tight_layout()
plt.savefig('brazil_2024_strateji.png', dpi=150, bbox_inches='tight')
plt.show()
print("✅ Grafik kaydedildi!")

# Adım 8: Tüm yarış olayları detaylı analiz
print("=== TÜM YARIŞI ETKİLEYEN OLAYLAR ===\n")

sc_messages = session.race_control_messages

# Sadece önemli olayları filtrele
important = sc_messages[
    sc_messages['Category'].isin(['SafetyCar', 'Flag']) |
    sc_messages['Message'].str.contains('COLLISION|RED FLAG|SAFETY CAR|VIRTUAL|INCIDENT|PENALTY|BLACK FLAG|DNF', na=False)
].copy()

print(important[['Time', 'Category', 'Message']].to_string())

print("\n\n=== HER OLAYDA VER VE NOR POZİSYONU ===")
key_laps = [1, 10, 20, 26, 27, 28, 29, 30, 31, 32, 33, 34, 38, 39, 40, 41, 42, 43, 50, 60, 69]

print(f"\n{'Tur':<6} {'VER Pos':<10} {'NOR Pos':<10} {'VER TyreLife':<14} {'NOR TyreLife'}")
print("-" * 55)
for lap in key_laps:
    ver_row = all_ver[all_ver['LapNumber'] == lap]
    nor_row = all_nor[all_nor['LapNumber'] == lap]
    
    ver_pos = ver_row['Position'].values[0] if len(ver_row) > 0 else '-'
    nor_pos = nor_row['Position'].values[0] if len(nor_row) > 0 else '-'
    ver_tyre = ver_row['TyreLife'].values[0] if len(ver_row) > 0 else '-'
    nor_tyre = nor_row['TyreLife'].values[0] if len(nor_row) > 0 else '-'
    
    print(f"{lap:<6} {ver_pos:<10} {nor_pos:<10} {ver_tyre:<14} {nor_tyre}")


# Red Flag çevresindeki mesajlar
sc_messages = session.race_control_messages
red_flag_idx = sc_messages[sc_messages['Message'] == 'RED FLAG'].index[0]

# Red flag öncesi ve sonrası 5 mesaj
print(sc_messages.loc[red_flag_idx-5 : red_flag_idx+5][['Time','Category','Message']].to_string())


# Adım 9: Monte Carlo Simülasyonu - İki Senaryo
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
N = 10000

# Gerçek tur süresi ortalamaları ve std (temiz turlardan)
ver_clean = all_ver[(all_ver['LapNumber'] > 5) & 
                    (all_ver['LapNumber'] < 27)]['LapTime'].dt.total_seconds()
nor_clean = all_nor[(all_nor['LapNumber'] > 5) & 
                    (all_nor['LapNumber'] < 27)]['LapTime'].dt.total_seconds()

ver_mean = ver_clean.mean()
ver_std  = ver_clean.std()
nor_mean = nor_clean.mean()
nor_std  = nor_clean.std()

print(f"VER ortalama tur: {ver_mean:.3f}s | std: {ver_std:.3f}s")
print(f"NOR ortalama tur: {nor_mean:.3f}s | std: {nor_std:.3f}s")

# Pit stop süresi
PIT_LOSS = 25.0  # saniye (inter pit stop)
SC_DELTA = 15.0  # SC altında kaybedilen süre (pit yapan için)

# Tur 28 sonrası kalan tur sayısı (Red Flag YOK senaryosu)
# Tur 28'den 69'a kadar = 41 tur kaldı
REMAINING_LAPS = 41

# Tur 28'de gerçek zaman farkı (NOR önde)
# NOR: 2. sıra, VER: 4-5. sıra arası, yaklaşık 15-20 sn önde
GAP_NOR_AHEAD = 18.0  # saniye (tahmini, SC öncesi)

print(f"\n=== SENARYO 1: Red Flag YOK, NOR SC'de pit yaptı ===")
print(f"NOR tur 28'de pit yaptı, taze lastik ama {SC_DELTA:.0f}sn kayıp")
print(f"VER pit yapmadı, 28 turlu lastikle devam")
print(f"Kalan tur: {REMAINING_LAPS}")

results_s1 = []
for _ in range(N):
    # NOR: taze lastik avantajı var ama SC'de zaman kaybetti
    nor_lap_advantage = np.random.normal(0.3, 0.15)  # taze lastik ~0.3s/tur avantaj
    nor_remaining_time = sum(np.random.normal(nor_mean - nor_lap_advantage, nor_std, REMAINING_LAPS))
    nor_remaining_time += SC_DELTA  # SC pit kaybı
    
    # VER: eski lastik dezavantajı, 28 tur daha yaşlı
    ver_lap_disadvantage = np.random.normal(0.4, 0.2)  # yaşlı lastik ~0.4s/tur yavaş
    ver_remaining_time = sum(np.random.normal(ver_mean + ver_lap_disadvantage, ver_std, REMAINING_LAPS))
    
    # Toplam zaman farkı (pozitif = NOR önde)
    time_diff = (ver_remaining_time - nor_remaining_time) + GAP_NOR_AHEAD
    results_s1.append(time_diff)

results_s1 = np.array(results_s1)
nor_wins_s1 = np.sum(results_s1 > 0) / N * 100

print(f"\nNOR kazanma ihtimali: %{nor_wins_s1:.1f}")
print(f"Ortalama fark: {np.mean(results_s1):.1f}sn (pozitif = NOR önde)")

print(f"\n=== SENARYO 2: Red Flag VAR, NOR SC'de PIT YAPMADI ===")
print(f"NOR SC'de bekleyip Red Flag'de bedavaya pit yaptı")
print(f"VER de Red Flag'de pit yaptı")
print(f"İkisi de taze lastikle restart, NOR 1. VER 2. sıradan")

# Tur 33'ten 69'a kadar = 37 tur
RESTART_LAPS = 37
GAP_AT_RESTART = 5.0  # NOR 1. sırada, VER 2. sırada, ~5sn fark

results_s2 = []
for _ in range(N):
    # Her ikisi de taze lastik, aynı koşullar
    # NOR 1. sıradan, VER 2. sıradan restart
    nor_restart = sum(np.random.normal(nor_mean, nor_std, RESTART_LAPS))
    ver_restart = sum(np.random.normal(ver_mean, ver_std, RESTART_LAPS))
    
    # VER geçebilir mi? Fark + VER'in hız avantajı
    ver_pace_advantage = np.random.normal(0.15, 0.1)  # VER biraz daha hızlı
    ver_restart_adj = sum(np.random.normal(ver_mean - ver_pace_advantage, ver_std, RESTART_LAPS))
    
    time_diff = (ver_restart_adj - nor_restart) + GAP_AT_RESTART
    results_s2.append(time_diff)

results_s2 = np.array(results_s2)
nor_wins_s2 = np.sum(results_s2 > 0) / N * 100

print(f"\nNOR kazanma ihtimali: %{nor_wins_s2:.1f}")
print(f"Ortalama fark: {np.mean(results_s2):.1f}sn (pozitif = NOR önde)")

# Grafik
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle('2024 Brazil GP — McLaren Strateji Simülasyonu\nMonte Carlo (N=10,000)', 
             fontsize=14, fontweight='bold')

# Senaryo 1
ax1.hist(results_s1, bins=80, color='#FF8000', alpha=0.7, edgecolor='none')
ax1.axvline(x=0, color='red', linestyle='--', linewidth=2, label='Esit')
ax1.axvline(x=np.mean(results_s1), color='blue', linestyle='-', linewidth=2, 
            label=f'Ort: {np.mean(results_s1):.1f}sn')
ax1.set_title(f'Senaryo 1: Red Flag YOK\nNOR SC\'de pit yaptı\nNOR kazanma ihtimali: %{nor_wins_s1:.1f}', 
              fontsize=11)
ax1.set_xlabel('Zaman Farkı (sn) — pozitif = NOR önde')
ax1.set_ylabel('Simülasyon Sayısı')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Senaryo 2
ax2.hist(results_s2, bins=80, color='#3671C6', alpha=0.7, edgecolor='none')
ax2.axvline(x=0, color='red', linestyle='--', linewidth=2, label='Esit')
ax2.axvline(x=np.mean(results_s2), color='orange', linestyle='-', linewidth=2,
            label=f'Ort: {np.mean(results_s2):.1f}sn')
ax2.set_title(f'Senaryo 2: Red Flag VAR, NOR SC\'de bekleyip\nRed Flag\'de pit yapti\nNOR kazanma ihtimali: %{nor_wins_s2:.1f}',
              fontsize=11)
ax2.set_xlabel('Zaman Farkı (sn) — pozitif = NOR önde')
ax2.set_ylabel('Simülasyon Sayısı')
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('brazil_2024_simulasyon.png', dpi=150, bbox_inches='tight')
plt.show()
print("\n✅ Simülasyon tamamlandi!")
print(f"\nOZET:")
print(f"Senaryo 1 (Red Flag yok, SC'de pit): NOR kazanma %{nor_wins_s1:.1f}")
print(f"Senaryo 2 (SC'de bekledi, RF'de pit): NOR kazanma %{nor_wins_s2:.1f}")


# Adım 10: Geliştirilmiş Senaryo 1 - VER'in zorunlu pit stop'u dahil
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
N = 10000

# Temiz tur süreleri
ver_clean = all_ver[(all_ver['LapNumber'] > 5) & 
                    (all_ver['LapNumber'] < 27)]['LapTime'].dt.total_seconds()
nor_clean = all_nor[(all_nor['LapNumber'] > 5) & 
                    (all_nor['LapNumber'] < 27)]['LapTime'].dt.total_seconds()

ver_mean = ver_clean.mean()
ver_std  = ver_clean.std()
nor_mean = nor_clean.mean()
nor_std  = nor_clean.std()

PIT_LOSS = 25.0       # VER pit stop kaybı (saniye)
NOR_TYRE_ADV = 0.3   # NOR taze lastik avantajı (sn/tur)
VER_TYRE_DEG = 0.4   # VER yaşlı lastik dezavantajı (sn/tur)
SC_LOSS = 15.0        # NOR'un SC'de pit yaparak kaybettiği süre

# Tur 28 sonrası durum:
# NOR: 5. sıra, taze lastik
# VER: 2. sıra, 28 turlu yaşlı lastik
# VER'in önde olduğu tahmini gap: ~18 saniye
GAP_VER_AHEAD = 18.0  # VER NOR'dan önde (saniye)

results = []
ver_pit_laps = []

for _ in range(N):
    # VER kaçıncı turda pit yapar? (tur 33-42 arası, yani SC sonrası 5-14. tur)
    ver_pit_lap = np.random.randint(33, 43)
    ver_pit_laps.append(ver_pit_lap)
    
    # Tur 28'den VER pit'e kadar geçen turlar
    laps_before_ver_pit = ver_pit_lap - 28
    # VER pit'ten yarış sonuna kadar kalan turlar  
    laps_after_ver_pit = 69 - ver_pit_lap

    # --- VER'in zamanı ---
    # Pit öncesi: yaşlı lastikle, her tur biraz daha yavaş
    ver_deg_per_lap = np.random.normal(VER_TYRE_DEG, 0.1)
    ver_before_pit = sum(np.random.normal(
        ver_mean + ver_deg_per_lap, ver_std, laps_before_ver_pit))
    
    # Pit kaybı
    ver_pit_time = np.random.normal(PIT_LOSS, 1.5)
    
    # Pit sonrası: taze lastikle
    ver_after_pit = sum(np.random.normal(ver_mean, ver_std, laps_after_ver_pit))
    
    ver_total = ver_before_pit + ver_pit_time + ver_after_pit

    # --- NOR'un zamanı ---
    # Tüm yarış boyunca taze lastik avantajıyla
    nor_tyre_adv = np.random.normal(NOR_TYRE_ADV, 0.1)
    nor_total = sum(np.random.normal(
        nor_mean - nor_tyre_adv, nor_std, 69 - 28))
    nor_total += SC_LOSS  # SC'de pit yaparak kaybettiği süre

    # Zaman farkı: pozitif = NOR önde
    # VER başlangıçta 18sn önde, ama NOR taze lastikle hızlanıyor
    time_diff = (ver_total - nor_total) + GAP_VER_AHEAD - PIT_LOSS
    results.append(time_diff)

results = np.array(results)
ver_pit_laps = np.array(ver_pit_laps)
nor_wins = np.sum(results > 0) / N * 100

print(f"=== GELİŞTİRİLMİŞ SENARYO 1 ===")
print(f"Red Flag YOK | NOR SC'de pit yaptı | VER zorunlu pit dahil")
print(f"\nNOR kazanma ihtimali: %{nor_wins:.1f}")
print(f"Ortalama fark: {np.mean(results):.1f}sn (pozitif = NOR önde)")
print(f"VER ortalama pit turu: {ver_pit_laps.mean():.1f}")
print(f"\nEn iyi durum NOR için: +{np.percentile(results, 95):.1f}sn")
print(f"En kötü durum NOR için: {np.percentile(results, 5):.1f}sn")

# Grafik
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle('2024 Brazil GP — Gelismis Senaryo 1\nRed Flag YOK: VER Pit Stop Dahil (N=10,000)', 
             fontsize=13, fontweight='bold')

# Sol: Zaman farkı dağılımı
ax1.hist(results, bins=80, color='#FF8000', alpha=0.7, edgecolor='none')
ax1.axvline(x=0, color='red', linestyle='--', linewidth=2, label='Esit')
ax1.axvline(x=np.mean(results), color='blue', linestyle='-', linewidth=2,
            label=f'Ort: {np.mean(results):.1f}sn')
ax1.axvline(x=np.percentile(results, 5), color='gray', linestyle=':', linewidth=1.5,
            label=f'%5: {np.percentile(results, 5):.1f}sn')
ax1.set_title(f'Zaman Farki Dagiliimi\nNOR kazanma ihtimali: %{nor_wins:.1f}', fontsize=11)
ax1.set_xlabel('Zaman Farki (sn) — pozitif = NOR onde')
ax1.set_ylabel('Simulasyon Sayisi')
ax1.legend(fontsize=9)
ax1.grid(True, alpha=0.3)

# Sağ: VER'in pit turuna göre sonuç
ax2.scatter(ver_pit_laps, results, alpha=0.05, color='#3671C6', s=5)
ax2.axhline(y=0, color='red', linestyle='--', linewidth=2, label='Esit')

# Her pit turu için ortalama
for lap in range(33, 43):
    mask = ver_pit_laps == lap
    if mask.sum() > 0:
        avg = np.mean(results[mask])
        ax2.scatter(lap, avg, color='orange', s=100, zorder=5)

ax2.set_title('VER Pit Turu vs Zaman Farki\n(turuncu = ortalama)', fontsize=11)
ax2.set_xlabel("VER'in Pit Turu")
ax2.set_ylabel('Zaman Farki (sn) — pozitif = NOR onde')
ax2.legend(fontsize=9)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('brazil_2024_senaryo1_gelismis.png', dpi=150, bbox_inches='tight')
plt.show()
print("Grafik kaydedildi!")


# Adım 11: Tam Senaryo 1 - VER + RUS + OCO dahil
np.random.seed(42)
N = 10000

# Gerçek tur süreleri
rus_clean = laps.pick_drivers('RUS').pick_quicklaps()
rus_clean = rus_clean[(rus_clean['LapNumber'] > 5) & 
                      (rus_clean['LapNumber'] < 27)]['LapTime'].dt.total_seconds()
oco_clean = laps.pick_drivers('OCO').pick_quicklaps()
oco_clean = oco_clean[(oco_clean['LapNumber'] > 5) & 
                      (oco_clean['LapNumber'] < 27)]['LapTime'].dt.total_seconds()

rus_mean = rus_clean.mean()
rus_std  = rus_clean.std()
oco_mean = oco_clean.mean()
oco_std  = oco_clean.std()

print(f"Tur ortalamaları:")
print(f"NOR: {nor_mean:.3f}s | VER: {ver_mean:.3f}s")
print(f"RUS: {rus_mean:.3f}s | OCO: {oco_mean:.3f}s")

REMAINING = 41  # Tur 28'den 69'a
PIT_LOSS = 25.0
SC_LOSS = 15.0

nor_positions = []  # NOR'un bitirdiği pozisyon

for _ in range(N):
    # --- NOR ---
    nor_tyre_adv = np.random.normal(0.3, 0.1)
    nor_time = sum(np.random.normal(nor_mean - nor_tyre_adv, nor_std, REMAINING))
    nor_time += SC_LOSS  # SC'de pit kaybı

    # --- VER: zorunlu pit dahil ---
    ver_pit_lap = np.random.randint(5, 15)  # SC sonrası kaç tur sonra pit
    ver_deg = np.random.normal(0.4, 0.1)
    ver_before = sum(np.random.normal(ver_mean + ver_deg, ver_std, ver_pit_lap))
    ver_pit = np.random.normal(PIT_LOSS, 1.5)
    ver_after = sum(np.random.normal(ver_mean, ver_std, REMAINING - ver_pit_lap))
    ver_time = ver_before + ver_pit + ver_after
    ver_gap = 18.0  # VER başta önde

    # --- RUS: tur 28'de NOR ile aynı anda pit yaptı ---
    # RUS NOR'dan ~2sn önce pit yaptı (F1 resmi verisine göre)
    rus_tyre_adv = np.random.normal(0.25, 0.1)
    rus_time = sum(np.random.normal(rus_mean - rus_tyre_adv, rus_std, REMAINING))
    rus_time += SC_LOSS
    rus_gap = 2.0  # RUS NOR'dan önce pit yaptı, biraz önde

    # --- OCO: SC'de pit yapmadı, önde kaldı ---
    oco_deg = np.random.normal(0.35, 0.1)
    oco_before_pit = np.random.randint(5, 12)  # kaç tur daha dayanır
    oco_before = sum(np.random.normal(oco_mean + oco_deg, oco_std, oco_before_pit))
    oco_pit = np.random.normal(PIT_LOSS, 1.5)
    oco_after = sum(np.random.normal(oco_mean, oco_std, REMAINING - oco_before_pit))
    oco_time = oco_before + oco_pit + oco_after
    oco_gap = 25.0  # OCO SC'de pit yapmadı, NOR'dan çok önde

    # Zaman karşılaştırması (düşük = daha iyi)
    times = {
        'NOR': nor_time,
        'VER': ver_time - ver_gap + PIT_LOSS,
        'RUS': rus_time - rus_gap,
        'OCO': oco_time - oco_gap,
    }

    sorted_times = sorted(times.items(), key=lambda x: x[1])
    nor_pos = [i+1 for i, (name, _) in enumerate(sorted_times) if name == 'NOR'][0]
    nor_positions.append(nor_pos)

nor_positions = np.array(nor_positions)

print(f"\n=== TAM SENARYO 1: Red Flag YOK ===")
print(f"NOR 1. bitirme ihtimali: %{np.sum(nor_positions==1)/N*100:.1f}")
print(f"NOR 2. bitirme ihtimali: %{np.sum(nor_positions==2)/N*100:.1f}")
print(f"NOR 3. bitirme ihtimali: %{np.sum(nor_positions==3)/N*100:.1f}")
print(f"NOR 4. bitirme ihtimali: %{np.sum(nor_positions==4)/N*100:.1f}")

# Grafik
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle('2024 Brazil GP — Tam Senaryo 1\nRed Flag YOK: VER + RUS + OCO Dahil (N=10,000)',
             fontsize=13, fontweight='bold')

# Sol: NOR'un pozisyon dağılımı
positions = [1, 2, 3, 4]
counts = [np.sum(nor_positions==p)/N*100 for p in positions]
colors = ['gold', 'silver', '#CD7F32', '#3671C6']
bars = ax1.bar([f'{p}.' for p in positions], counts, color=colors, 
                edgecolor='black', linewidth=0.5)
for bar, count in zip(bars, counts):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
             f'%{count:.1f}', ha='center', fontsize=12, fontweight='bold')
ax1.set_title("NOR'un Bitis Pozisyonu Dagilimi\n(Red Flag olmayan senaryoda)", fontsize=11)
ax1.set_xlabel('Pozisyon')
ax1.set_ylabel('Ihtimal (%)')
ax1.set_ylim(0, max(counts) * 1.2)
ax1.grid(True, alpha=0.3, axis='y')

# Sağ: Rakip karşılaştırması
drivers = ['NOR\n(taze lastik\nSC pit)', 'VER\n(pit yapacak\n~tur 35-40)', 
           'RUS\n(taze lastik\nSC pit)', 'OCO\n(yaşlı lastik\npit yapmadi)']
win_probs = [
    np.sum(nor_positions==1)/N*100,
    100 - np.sum(nor_positions==1)/N*100 - 20,  # tahmini
    20,
    10
]
colors2 = ['#FF8000', '#3671C6', '#00D2BE', '#0090FF']
ax2.bar(drivers, [np.sum(nor_positions==1)/N*100,
                   np.sum(nor_positions>1)/N*100 * 0.5,
                   np.sum(nor_positions>1)/N*100 * 0.35,
                   np.sum(nor_positions>1)/N*100 * 0.15],
        color=colors2, edgecolor='black', linewidth=0.5)
ax2.set_title('SC sonrasi rekabet\n(Red Flag yok senaryosu)', fontsize=11)
ax2.set_ylabel('Kazanma Ihtimali (%)')
ax2.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('brazil_2024_senaryo1_tam.png', dpi=150, bbox_inches='tight')
plt.show()
print("\nGrafik kaydedildi!")

# Adım 12: Senaryo 2 - RUS faktörü dahil
all_rus = laps.pick_drivers('RUS').reset_index(drop=True)

print("=== RUS RESTART SONRASI TURLARI ===")
print(all_rus[all_rus['LapNumber'] >= 33][['LapNumber','Position','LapTime','TyreLife']].to_string())

print("\n=== RESTART SIRASI (Tur 33 sonrası ilk temiz turlar) ===")
for driver in ['NOR', 'RUS', 'VER', 'OCO']:
    driver_laps = laps.pick_drivers(driver)
    post_restart = driver_laps[driver_laps['LapNumber'].between(34, 45)]
    clean = post_restart['LapTime'].dt.total_seconds().dropna()
    if len(clean) > 0:
        print(f"{driver}: ortalama {clean.mean():.3f}s | hız farkı NOR'a göre: {clean.mean() - nor_mean:.3f}s")


# Adım 13: Nihai Simülasyon - Her iki senaryo RUS dahil
np.random.seed(42)
N = 10000

# Restart sonrası gerçek hız verileri (temiz turlardan)
restart_laps = slice(44, 69)  # SC sonrası temiz turlar

def get_clean_mean_std(driver_abbr, start_lap, end_lap):
    d = laps.pick_drivers(driver_abbr)
    clean = d[(d['LapNumber'] >= start_lap) & 
              (d['LapNumber'] <= end_lap)]['LapTime'].dt.total_seconds().dropna()
    return clean.mean(), clean.std()

nor_r_mean, nor_r_std = get_clean_mean_std('NOR', 47, 69)
ver_r_mean, ver_r_std = get_clean_mean_std('VER', 47, 69)
rus_r_mean, rus_r_std = get_clean_mean_std('RUS', 47, 69)
oco_r_mean, oco_r_std = get_clean_mean_std('OCO', 47, 69)

print("Restart sonrasi gercek hizlar (tur 47-69):")
print(f"NOR: {nor_r_mean:.3f}s | VER: {ver_r_mean:.3f}s")
print(f"RUS: {rus_r_mean:.3f}s | OCO: {oco_r_mean:.3f}s")

# ============================================================
# SENARYO 1: Red Flag YOK, NOR SC'de pit yapti
# NOR vs RUS (ikisi de SC'de pit yapti, taze lastik)
# VER zorunlu pit yapacak, OCO yaşlı lastikle
# ============================================================
s1_nor_pos = []
s1_rus_pos = []

for _ in range(N):
    REMAINING = 41  # tur 28'den 69'a
    PIT_LOSS = 25.0
    SC_LOSS = 15.0  # SC'de pit yapmanın kaybı

    # NOR: taze lastik, SC kaybı var, 5. sıradan başlıyor
    nor_time = sum(np.random.normal(nor_r_mean, nor_r_std, REMAINING)) + SC_LOSS
    
    # RUS: taze lastik, SC kaybı var, NOR'dan ~2sn önce pit yaptı (önde)
    rus_gap = np.random.normal(2.0, 0.5)  # RUS NOR'dan önde
    rus_time = sum(np.random.normal(rus_r_mean, rus_r_std, REMAINING)) + SC_LOSS - rus_gap
    
    # VER: zorunlu pit yapacak (tur 33-42 arası)
    ver_pit_in = np.random.randint(5, 15)
    ver_deg = np.random.normal(0.5, 0.15)
    ver_time = (sum(np.random.normal(ver_r_mean + ver_deg, ver_r_std, ver_pit_in)) +
                np.random.normal(PIT_LOSS, 1.5) +
                sum(np.random.normal(ver_r_mean, ver_r_std, REMAINING - ver_pit_in)))
    ver_gap = -18.0  # VER NOR'dan önde başlıyor (negatif = VER önde)
    ver_time += ver_gap
    
    # OCO: pit yapmadı, yaşlı lastik, önde ama yavaşlayacak
    oco_deg = np.random.normal(0.4, 0.1)
    oco_pit_in = np.random.randint(3, 10)
    oco_time = (sum(np.random.normal(oco_r_mean + oco_deg, oco_r_std, oco_pit_in)) +
                np.random.normal(PIT_LOSS, 1.5) +
                sum(np.random.normal(oco_r_mean, oco_r_std, REMAINING - oco_pit_in)))
    oco_gap = -25.0  # OCO çok önde
    oco_time += oco_gap

    times_s1 = {'NOR': nor_time, 'RUS': rus_time, 'VER': ver_time, 'OCO': oco_time}
    sorted_s1 = sorted(times_s1.items(), key=lambda x: x[1])
    s1_nor_pos.append([i+1 for i, (n, _) in enumerate(sorted_s1) if n == 'NOR'][0])
    s1_rus_pos.append([i+1 for i, (n, _) in enumerate(sorted_s1) if n == 'RUS'][0])

s1_nor_pos = np.array(s1_nor_pos)
s1_rus_pos = np.array(s1_rus_pos)

print(f"\n=== SENARYO 1: Red Flag YOK ===")
print(f"NOR 1. bitirme: %{np.sum(s1_nor_pos==1)/N*100:.1f}")
print(f"NOR 2. bitirme: %{np.sum(s1_nor_pos==2)/N*100:.1f}")
print(f"NOR 3. bitirme: %{np.sum(s1_nor_pos==3)/N*100:.1f}")
print(f"RUS 1. bitirme: %{np.sum(s1_rus_pos==1)/N*100:.1f}")
print(f"RUS 2. bitirme: %{np.sum(s1_rus_pos==2)/N*100:.1f}")

# ============================================================
# SENARYO 2: Red Flag VAR, NOR SC'de bekleyip RF'de pit yapti
# Restart: OCO 1., VER 2., GAS 3., NOR 4., RUS 5.
# ============================================================
s2_nor_pos = []

for _ in range(N):
    RESTART = 37  # tur 33'ten 69'a

    # NOR: taze lastik, 4. sıradan restart
    nor_gap = 0.0  # referans nokta
    nor_time = sum(np.random.normal(nor_r_mean, nor_r_std, RESTART))

    # VER: taze lastik, 2. sıradan restart, ~5sn önde
    ver_gap = np.random.normal(5.0, 1.0)
    ver_time = sum(np.random.normal(ver_r_mean, ver_r_std, RESTART)) - ver_gap

    # RUS: taze lastik, 5. sıradan restart, ~2sn geride
    rus_gap = np.random.normal(-2.0, 0.5)
    rus_time = sum(np.random.normal(rus_r_mean, rus_r_std, RESTART)) - rus_gap

    # OCO: taze lastik, 1. sıradan restart, ~15sn önde
    oco_gap = np.random.normal(15.0, 2.0)
    oco_time = sum(np.random.normal(oco_r_mean, oco_r_std, RESTART)) - oco_gap

    times_s2 = {'NOR': nor_time, 'VER': ver_time, 'RUS': rus_time, 'OCO': oco_time}
    sorted_s2 = sorted(times_s2.items(), key=lambda x: x[1])
    s2_nor_pos.append([i+1 for i, (n, _) in enumerate(sorted_s2) if n == 'NOR'][0])

s2_nor_pos = np.array(s2_nor_pos)

print(f"\n=== SENARYO 2: Red Flag VAR, NOR SC'de bekledi ===")
for p in [1, 2, 3, 4]:
    print(f"NOR {p}. bitirme: %{np.sum(s2_nor_pos==p)/N*100:.1f}")

# ============================================================
# NİHAİ GRAFİK
# ============================================================
fig, axes = plt.subplots(1, 2, figsize=(16, 8))
fig.suptitle('2024 Brazil GP — Nihai Simülasyon\nRUS + VER + OCO Faktörlü (N=10,000)',
             fontsize=14, fontweight='bold')

positions = [1, 2, 3, 4]
colors = ['gold', 'silver', '#CD7F32', '#aaaaaa']

# Senaryo 1
s1_counts = [np.sum(s1_nor_pos==p)/N*100 for p in positions]
bars1 = axes[0].bar([f'{p}.' for p in positions], s1_counts, color=colors,
                    edgecolor='black', linewidth=0.8)
for bar, val in zip(bars1, s1_counts):
    if val > 0.5:
        axes[0].text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
                     f'%{val:.1f}', ha='center', fontsize=13, fontweight='bold')
axes[0].set_title('Senaryo 1: Red Flag YOK\nNOR SC\'de pit yapti\n(VER + RUS + OCO dahil)',
                  fontsize=11)
axes[0].set_xlabel("NOR'un Bitis Pozisyonu")
axes[0].set_ylabel('Ihtimal (%)')
axes[0].set_ylim(0, 70)
axes[0].grid(True, alpha=0.3, axis='y')

# Senaryo 2
s2_counts = [np.sum(s2_nor_pos==p)/N*100 for p in positions]
bars2 = axes[1].bar([f'{p}.' for p in positions], s2_counts, color=colors,
                    edgecolor='black', linewidth=0.8)
for bar, val in zip(bars2, s2_counts):
    if val > 0.5:
        axes[1].text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
                     f'%{val:.1f}', ha='center', fontsize=13, fontweight='bold')
axes[1].set_title('Senaryo 2: Red Flag VAR\nNOR SC\'de bekleyip RF\'de pit yapti\n(RUS + VER + OCO dahil)',
                  fontsize=11)
axes[1].set_xlabel("NOR'un Bitis Pozisyonu")
axes[1].set_ylabel('Ihtimal (%)')
axes[1].set_ylim(0, 70)
axes[1].grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('brazil_2024_nihai_simulasyon.png', dpi=150, bbox_inches='tight')
plt.show()
print("\n=== OZET ===")
print(f"Senaryo 1 - NOR KAZANMA: %{np.sum(s1_nor_pos==1)/N*100:.1f}")
print(f"Senaryo 2 - NOR KAZANMA: %{np.sum(s2_nor_pos==1)/N*100:.1f}")
print("Grafik kaydedildi!")

# Adım 14: Düzeltilmiş nihai simülasyon - doğru temiz tur aralığı
np.random.seed(42)
N = 10000

# Sadece gerçekten temiz turlar: 2. SC sonrası, 43-69 arası
def get_clean(driver, start, end):
    d = laps.pick_drivers(driver)
    clean = d[(d['LapNumber'] >= start) & 
              (d['LapNumber'] <= end) &
              (d['LapTime'].dt.total_seconds() < 85)]['LapTime'].dt.total_seconds().dropna()
    return clean.mean(), clean.std()

nor_m, nor_s = get_clean('NOR', 47, 69)
ver_m, ver_s = get_clean('VER', 47, 69)
rus_m, rus_s = get_clean('RUS', 47, 69)
oco_m, oco_s = get_clean('OCO', 47, 69)

print("Temiz tur hizlari (< 85sn filtreli):")
print(f"NOR: {nor_m:.3f}s | VER: {ver_m:.3f}s")
print(f"RUS: {rus_m:.3f}s | OCO: {oco_m:.3f}s")

PIT_LOSS = 25.0
SC_LOSS = 15.0

# ========== SENARYO 1: Red Flag YOK ==========
s1_nor_pos = []
for _ in range(N):
    REMAINING = 41

    # NOR: taze lastik, SC kaybı, 5. sıradan
    nor_t = sum(np.random.normal(nor_m, nor_s, REMAINING)) + SC_LOSS

    # RUS: taze lastik, SC kaybı, NOR'dan ~2sn önde
    rus_gap = np.random.normal(2.0, 0.5)
    rus_t = sum(np.random.normal(rus_m, rus_s, REMAINING)) + SC_LOSS - rus_gap

    # VER: zorunlu pit, önde başlıyor
    ver_pit = np.random.randint(5, 15)
    ver_deg = np.random.normal(0.4, 0.1)
    ver_t = (sum(np.random.normal(ver_m + ver_deg, ver_s, ver_pit)) +
             np.random.normal(PIT_LOSS, 1.5) +
             sum(np.random.normal(ver_m, ver_s, REMAINING - ver_pit))) - 18.0

    # OCO: yaşlı lastik, çok önde ama yavaşlayacak
    oco_deg = np.random.normal(0.5, 0.1)
    oco_pit = np.random.randint(3, 8)
    oco_t = (sum(np.random.normal(oco_m + oco_deg, oco_s, oco_pit)) +
             np.random.normal(PIT_LOSS, 1.5) +
             sum(np.random.normal(oco_m, oco_s, REMAINING - oco_pit))) - 25.0

    times = {'NOR': nor_t, 'RUS': rus_t, 'VER': ver_t, 'OCO': oco_t}
    sorted_t = sorted(times.items(), key=lambda x: x[1])
    s1_nor_pos.append([i+1 for i,(n,_) in enumerate(sorted_t) if n=='NOR'][0])

s1_nor_pos = np.array(s1_nor_pos)

print(f"\n=== SENARYO 1: Red Flag YOK ===")
for p in [1,2,3,4]:
    print(f"NOR {p}. bitirme: %{np.sum(s1_nor_pos==p)/N*100:.1f}")

# ========== SENARYO 2: Red Flag VAR, NOR SC'de bekleyip RF'de pit ==========
s2_nor_pos = []
for _ in range(N):
    RESTART = 37  # tur 33-69

    # NOR: taze lastik, 4. sıradan restart
    nor_t = sum(np.random.normal(nor_m, nor_s, RESTART))

    # VER: taze lastik, 2. sıradan, ~5sn önde
    ver_gap = np.random.normal(5.0, 1.0)
    ver_t = sum(np.random.normal(ver_m, ver_s, RESTART)) - ver_gap

    # RUS: taze lastik, 5. sıradan, ~2sn geride
    rus_gap = np.random.normal(-2.0, 0.5)
    rus_t = sum(np.random.normal(rus_m, rus_s, RESTART)) - rus_gap

    # OCO: taze lastik, 1. sıradan, ~15sn önde
    oco_gap = np.random.normal(15.0, 2.0)
    oco_t = sum(np.random.normal(oco_m, oco_s, RESTART)) - oco_gap

    times = {'NOR': nor_t, 'VER': ver_t, 'RUS': rus_t, 'OCO': oco_t}
    sorted_t = sorted(times.items(), key=lambda x: x[1])
    s2_nor_pos.append([i+1 for i,(n,_) in enumerate(sorted_t) if n=='NOR'][0])

s2_nor_pos = np.array(s2_nor_pos)

print(f"\n=== SENARYO 2: Red Flag VAR, NOR SC'de bekledi ===")
for p in [1,2,3,4]:
    print(f"NOR {p}. bitirme: %{np.sum(s2_nor_pos==p)/N*100:.1f}")

# ========== GRAFIK ==========
fig, axes = plt.subplots(1, 2, figsize=(16, 8))
fig.suptitle('2024 Brazil GP — Nihai Simulasyon\nRUS + VER + OCO Faktorlu (N=10,000)',
             fontsize=14, fontweight='bold')

positions = [1, 2, 3, 4]
colors = ['gold', 'silver', '#CD7F32', '#aaaaaa']

for ax, pos_arr, title in zip(axes,
    [s1_nor_pos, s2_nor_pos],
    ["Senaryo 1: Red Flag YOK\nNOR SC'de pit yapti\n(VER + RUS + OCO dahil)",
     "Senaryo 2: Red Flag VAR\nNOR SC'de bekleyip RF'de pit yapti\n(RUS + VER + OCO dahil)"]):
    
    counts = [np.sum(pos_arr==p)/N*100 for p in positions]
    bars = ax.bar([f'{p}.' for p in positions], counts, color=colors,
                  edgecolor='black', linewidth=0.8)
    for bar, val in zip(bars, counts):
        if val > 0.3:
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
                    f'%{val:.1f}', ha='center', fontsize=13, fontweight='bold')
    ax.set_title(title, fontsize=11)
    ax.set_xlabel("NOR'un Bitis Pozisyonu")
    ax.set_ylabel('Ihtimal (%)')
    ax.set_ylim(0, 80)
    ax.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('brazil_2024_nihai_simulasyon.png', dpi=150, bbox_inches='tight')
plt.show()

print(f"\n=== OZET ===")
print(f"Senaryo 1 - NOR KAZANMA: %{np.sum(s1_nor_pos==1)/N*100:.1f}")
print(f"Senaryo 2 - NOR KAZANMA: %{np.sum(s2_nor_pos==1)/N*100:.1f}")
print("Grafik kaydedildi!")


# Adım 15: Düzeltme - ilk yarı temiz hızları kullan
np.random.seed(42)
N = 10000

# İlk yarı temiz turlar (6-27) - tüm sürücüler eşit koşulda
def get_first_half(driver):
    d = laps.pick_drivers(driver)
    clean = d[(d['LapNumber'] >= 6) & 
              (d['LapNumber'] <= 27)]['LapTime'].dt.total_seconds().dropna()
    return clean.mean(), clean.std()

nor_m, nor_s = get_first_half('NOR')
ver_m, ver_s = get_first_half('VER')
rus_m, rus_s = get_first_half('RUS')
oco_m, oco_s = get_first_half('OCO')

print("Ilk yari temiz hizlar (tur 6-27):")
print(f"NOR: {nor_m:.3f}s | VER: {ver_m:.3f}s")
print(f"RUS: {rus_m:.3f}s | OCO: {oco_m:.3f}s")

PIT_LOSS = 25.0
SC_LOSS = 15.0

# ========== SENARYO 1: Red Flag YOK ==========
s1_nor_pos = []
for _ in range(N):
    REMAINING = 41

    # NOR: taze lastik, SC kaybı, 5. sıradan
    nor_t = sum(np.random.normal(nor_m, nor_s, REMAINING)) + SC_LOSS

    # RUS: taze lastik, SC kaybı, NOR'dan ~2sn önde
    rus_gap = np.random.normal(2.0, 0.5)
    rus_t = sum(np.random.normal(rus_m, rus_s, REMAINING)) + SC_LOSS - rus_gap

    # VER: zorunlu pit, 18sn önde başlıyor
    ver_pit = np.random.randint(5, 15)
    ver_deg = np.random.normal(0.4, 0.1)
    ver_t = (sum(np.random.normal(ver_m + ver_deg, ver_s, ver_pit)) +
             np.random.normal(PIT_LOSS, 1.5) +
             sum(np.random.normal(ver_m, ver_s, REMAINING - ver_pit))) - 18.0

    # OCO: yaşlı lastik, çok önde
    oco_deg = np.random.normal(0.5, 0.1)
    oco_pit = np.random.randint(3, 8)
    oco_t = (sum(np.random.normal(oco_m + oco_deg, oco_s, oco_pit)) +
             np.random.normal(PIT_LOSS, 1.5) +
             sum(np.random.normal(oco_m, oco_s, REMAINING - oco_pit))) - 25.0

    times = {'NOR': nor_t, 'RUS': rus_t, 'VER': ver_t, 'OCO': oco_t}
    sorted_t = sorted(times.items(), key=lambda x: x[1])
    s1_nor_pos.append([i+1 for i,(n,_) in enumerate(sorted_t) if n=='NOR'][0])

s1_nor_pos = np.array(s1_nor_pos)
print(f"\n=== SENARYO 1: Red Flag YOK ===")
for p in [1,2,3,4]:
    print(f"NOR {p}. bitirme: %{np.sum(s1_nor_pos==p)/N*100:.1f}")

# ========== SENARYO 2: Red Flag VAR ==========
s2_nor_pos = []
for _ in range(N):
    RESTART = 37

    nor_t  = sum(np.random.normal(nor_m, nor_s, RESTART))
    ver_t  = sum(np.random.normal(ver_m, ver_s, RESTART)) - np.random.normal(5.0, 1.0)
    rus_t  = sum(np.random.normal(rus_m, rus_s, RESTART)) + np.random.normal(2.0, 0.5)
    oco_t  = sum(np.random.normal(oco_m, oco_s, RESTART)) - np.random.normal(15.0, 2.0)

    times = {'NOR': nor_t, 'VER': ver_t, 'RUS': rus_t, 'OCO': oco_t}
    sorted_t = sorted(times.items(), key=lambda x: x[1])
    s2_nor_pos.append([i+1 for i,(n,_) in enumerate(sorted_t) if n=='NOR'][0])

s2_nor_pos = np.array(s2_nor_pos)
print(f"\n=== SENARYO 2: Red Flag VAR ===")
for p in [1,2,3,4]:
    print(f"NOR {p}. bitirme: %{np.sum(s2_nor_pos==p)/N*100:.1f}")

# ========== GRAFIK ==========
fig, axes = plt.subplots(1, 2, figsize=(16, 8))
fig.suptitle('2024 Brazil GP — Nihai Simulasyon\nRUS + VER + OCO Faktorlu (N=10,000)',
             fontsize=14, fontweight='bold')

positions = [1, 2, 3, 4]
colors = ['gold', 'silver', '#CD7F32', '#aaaaaa']

for ax, pos_arr, title in zip(axes,
    [s1_nor_pos, s2_nor_pos],
    ["Senaryo 1: Red Flag YOK\nNOR SC'de pit yapti (VER+RUS+OCO dahil)",
     "Senaryo 2: Red Flag VAR\nNOR SC'de bekleyip RF'de pit yapti"]):

    counts = [np.sum(pos_arr==p)/N*100 for p in positions]
    bars = ax.bar([f'{p}.' for p in positions], counts, color=colors,
                  edgecolor='black', linewidth=0.8)
    for bar, val in zip(bars, counts):
        if val > 0.3:
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
                    f'%{val:.1f}', ha='center', fontsize=13, fontweight='bold')
    ax.set_title(title, fontsize=11)
    ax.set_xlabel("NOR'un Bitis Pozisyonu")
    ax.set_ylabel('Ihtimal (%)')
    ax.set_ylim(0, 80)
    ax.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('brazil_2024_nihai_simulasyon.png', dpi=150, bbox_inches='tight')
plt.show()

print(f"\n=== OZET ===")
print(f"Senaryo 1 - NOR KAZANMA: %{np.sum(s1_nor_pos==1)/N*100:.1f}")
print(f"Senaryo 2 - NOR KAZANMA: %{np.sum(s2_nor_pos==1)/N*100:.1f}")
print("Grafik kaydedildi!")