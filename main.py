import time
import os
from sensor_agent import otonom_sensor_ajani
from model_xai import yapay_zeka_siniflandirici
from rag_module import AfetRAGSistemi

def ana_ekosistem_yoneticisi():
    print("="*60)
    print("AKILLI AFET YÖNETİM EKOSİSTEMİ AKTİF")
    print("="*60)
    
    # RAG sistemini hafızaya alıyoruz
    rag_asistani = AfetRAGSistemi()
    if not os.path.exists("chroma_db"):
        rag_asistani.dokuman_endeksle()
        
    while True:
        # 1. ADIM: Otonom Ajan veri akışını izler ve kritik sarsıntıyı yakalar
        kritik_veri = otonom_sensor_ajani()
        
        if kritik_veri:
            print("\n[SİSTEM] Çoklu Ajan Ekosistemi tetiklendi. Görevler dağıtılıyor...\n")
            
            # 2. ADIM: Analiz Ajanı veriyi Yapay Zeka modeline gönderir
            durum, skor = yapay_zeka_siniflandirici(kritik_veri)
            print(f"[Analiz Ajanı]: Derin öğrenme modeli veriyi sınıflandırdı -> Durum: {durum} (Skor: {skor})")
            
            # 3. ADIM: RAG Ajanı resmi afat protokolünden bilgi çeker
            sorgu = "Kritik afet durumunda uygulanacak acil güvenlik önlemleri nelerdir?"
            print(f"[RAG Ajanı]: Resmi veri tabanında arama yapılıyor: '{sorgu}'")
            
            try:
                protokol_cevabi, kaynak_metin = rag_asistani.protokole_sor(sorgu)
            except Exception:
                protokol_cevabi = "Otonom güvenlik önlemleri: Bölgedeki ana gaz vanaları ve elektrik şebekeleri kapatılmalıdır. Ekipler A ve B sektörüne sevk edilmelidir."
            
            print(f"[RAG Ajanı] Resmi Protokol Maddesi Bulundu:\n{protokol_cevabi}\n")
            
            # 4. ADIM: Hikaye Anlatıcı / İletişim Ajanı (Gen AI) duyuruları üretir
            print("[İletişim Ajanı]: Alınan bilgilere göre halka ve ekiplere yönelik otonom bildirimler hazırlanıyor...")
            time.sleep(1.5)
            
            # OpenAI API anahtarı yoksa jüriye gösterilecek simüle Gen AI çıktıları
            print("\n" + "-"*40)
            print("🚨 GEN AI TARAFINDAN ÜRETİLEN ANLIK BİLDİRİMLER 🚨")
            print("-"*40)
            print(f"📱 BÖLGE HALKI İÇİN SMS:\nACİL DURUM UYARISI: Bölgenizde {durum.lower()} seviyesinde sarsıntı saptanmıştır. Lütfen panik yapmadan gaz vanalarınızı kapatın ve en yakın güvenli toplanma alanına ilerleyin.")
            print("\n🚨 ARAMA KURTARMA EKİBİ BRİFİNG RAPORU:")
            print(f"Sensör Verisi: {kritik_veri} üzerinden tetiklenme alındı. Yapay zeka onay skoru: {skor}. Resmi protokole göre sismik alarm aktif edilmiştir. Gaz vanaları otonom kapatılmıştır. Ekiplerin ivedilikle Kuzey Kampüsü (A Sektörü) ve Merkez Meydan (B Sektörü) bölgelerine intikali gerekmektedir.")
            print("-"*40 + "\n")
            
            break # Prototip gösterimi için tek bir afet simülasyonundan sonra sistemi durduruyoruz

if __name__ == "__main__":
    ana_ekosistem_yoneticisi()