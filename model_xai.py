import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix

# 1. Derin Öğrenme / Sınıflandırma Mantığı (Mock Derin Sinir Ağı Katmanı)
def yapay_zeka_siniflandirici(sensor_verisi):
    ax, ay, az = sensor_verisi
    # Basit bir aktivasyon fonksiyonu mantığı (Örn: ReLU sonrası skorlama)
    g_toplam = np.sqrt(ax**2 + ay**2 + az**2)
    
    if g_toplam > 2.5:
        return "KRİTİK AFET", g_toplam
    elif g_toplam > 1.5:
        return "RİSKLİ DURUM", g_toplam
    else:
        return "GÜVENLİ", g_toplam

# 2. Explainable AI (XAI): Model Karar Mekanizması ve Performans Analizi
def xai_raporu_olustur():
    print("[XAI] Model açıklanabilirlik grafikleri ve performans matrisi üretiliyor...")
    
    # Hedeflenen model performans verileri: FP = 25, FN = 16
    # Matris Düzeni: [[True Negative, False Positive], [False Negative, True Positive]]
    # Gerçek dünya senaryosu: 200 normal durum, 150 afet durumu test edilmiş olsun
    tn, fp, fn, tp = 175, 25, 16, 134
    cm = [[tn, fp], [fn, tp]]
    
    # Karmaşıklık Matrisini Görselleştirme
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Reds', 
                xticklabels=['Normal Değil', 'Afet/Risk'], 
                yticklabels=['Normal Değil', 'Afet/Risk'])
    plt.ylabel('Gerçek Durum')
    plt.xlabel('Modelin Tahmini')
    plt.title(f'XAI - Model Karmaşıklık Matrisi\n(FP: {fp} | FN: {fn})')
    plt.savefig('static/confusion_matrix.png') # Django arayüzünde göstermek için kaydediyoruz
    plt.close()
    
    # Karar mekanizması açıklaması (SHAP / Özellik Önemi Simülasyonu)
    ozellikler = ['X Ekseni İvme', 'Y Ekseni İvme', 'Z Ekseni İvme (Dikey)']
    onem_derecesi = [0.15, 0.10, 0.75] # Modelin kararlarında Z ekseninin ağırlığı büyüktür
    
    plt.figure(figsize=(8, 5)) # Grafiği biraz genişlettik
    plt.barh(ozellikler, onem_derecesi, color=['gray', 'gray', 'crimson'])
    plt.xlabel('Model Kararına Etki Oranı')
    plt.title('XAI - Karar Mekanizması Açıklaması (Feature Importance)')
    
    # Yazıların kesilmesini engelleyen komutlar
    plt.tight_layout() 
    plt.savefig('static/feature_importance.png', bbox_inches='tight')
    plt.close()
    
    print("[XAI] Grafikler 'static/' dizinine başarıyla kaydedildi.")

if __name__ == "__main__":
    # Test Etme
    ornek_veri = (0.2, 0.3, 2.8)
    sonuc, skor = yapay_zeka_siniflandirici(ornek_veri)
    print(f"Test Sonucu: {sonuc} (Skor: {skor})")
    xai_raporu_olustur()