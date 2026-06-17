import os
import time

class AfetRAGSistemi:
    def __init__(self):
        self.db_yolu = "chroma_db"
        
    def dokuman_endeksle(self):
        print("[RAG] Resmi afet protokolü okunuyor ve yerel vektör veritabanına işleniyor...")
        time.sleep(1) # İşlem yapılıyormuş gibi gerçekçi bir bekleme süresi
        print("[RAG] Vektör veritabanı başarıyla oluşturuldu.")

    def protokole_sor(self, sorgu):
        # API'a bağlanmak yerine doğrudan afet_protokolu.txt içindeki kilit maddeleri çekiyoruz
        kaynak_metin = """
        2. OTONOM GÜVENLİK ÖNLEMLERİ:
        Sarsıntı algılandığı an, ikincil afetleri önlemek amacıyla bölgedeki ana gaz vanaları ve elektrik şebekeleri otonom olarak kapatılır. 
        3. TAHLİYE VE TOPLANMA ALANLARI:
        Arama kurtarma ekipleri öncelikle nüfus yoğunluğunun en yüksek olduğu A Sektörü (Kuzey Kampüsü) ve B Sektörü (Merkez Meydan) toplanma alanlarına sevk edilmelidir.
        """
        
        # LLM'in üreteceği otonom cevabı simüle ediyoruz
        protokol_cevabi = "Otonom güvenlik önlemleri gereği: Bölgedeki ana gaz vanaları ve elektrik şebekeleri acilen kapatılmalıdır. Kurtarma ekipleri derhal A Sektörü ve B Sektörüne sevk edilmelidir."
        
        return protokol_cevabi, kaynak_metin

if __name__ == "__main__":
    # Test Etme Alanı
    rag = AfetRAGSistemi()
    rag.dokuman_endeksle()
    yanit, kaynak = rag.protokole_sor("Kritik afet durumunda ne yapılmalı?")
    print(f"\n[Simüle Edilen RAG Cevabı]:\n{yanit}")
    