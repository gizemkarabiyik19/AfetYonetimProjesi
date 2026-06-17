import time
import random
import sqlite3
from datetime import datetime

# Veritabanı Kurulumu
def init_db():
    conn = sqlite3.connect('afet_sistemi.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sensor_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            ax REAL, ay REAL, az REAL,
            durum TEXT
        )
    ''')
    conn.commit()
    conn.close()

# Otonom Giriş Ajanı: Ekranı/Veriyi İzler ve Kaydeder
def otonom_sensor_ajani():
    print("[AJAN] Sensör izleme ajanı başlatıldı. Veri akışı dinleniyor...")
    init_db()
    
    while True:
        # MPU6050 ivmeölçer verilerini simüle et (ax, ay, az g-kuvveti)
        # Normal şartlarda değerler 0 ile 0.5 arasında salınsın
        ax = round(random.uniform(0.0, 0.4), 2)
        ay = round(random.uniform(0.0, 0.4), 2)
        
        # Rastgele zamanlarda deprem/sarsıntı simüle et (Değer fırlasın)
        if random.random() < 0.9:  # %90 ihtimalle sarsıntı olsun
            az = round(random.uniform(1.5, 3.5), 2)
            durum = "Yüksek Sarsıntı"
        else:
            az = round(random.uniform(0.0, 0.5), 2)
            durum = "Normal"
            
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Veritabanına otonom kayıt
        conn = sqlite3.connect('afet_sistemi.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO sensor_logs (timestamp, ax, ay, az, durum) VALUES (?, ?, ?, ?, ?)",
                       (timestamp, ax, ay, az, durum))
        conn.commit()
        conn.close()
        
        print(f"[{timestamp}] [Sensör Kaydı] AX: {ax}, AY: {ay}, AZ: {az} -> Durum: {durum}")
        
        # Kritik eşik kontrolü (Ajanın otonom karar mekanizması)
        if az > 1.5:
            print("\n🚨 [ALARM] Otonom Ajan kritik eşik aşımı tespit etti! Sistem tetikleniyor...\n")
            return (ax, ay, az) # Alarm durumunda veriyi döndür ve ana sistemi uyandır
            
        time.sleep(1) # Her saniye bir veri oku

if __name__ == "__main__":
    otonom_sensor_ajani()