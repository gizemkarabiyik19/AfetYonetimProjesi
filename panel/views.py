from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import random # Dinamik koordinat üretmek için eklendi

from sensor_agent import otonom_sensor_ajani
from model_xai import yapay_zeka_siniflandirici
from rag_module import AfetRAGSistemi

def ana_panel(request):
    kritik_veri = otonom_sensor_ajani()
    if kritik_veri:
        durum, skor = yapay_zeka_siniflandirici(kritik_veri)
        rag = AfetRAGSistemi()
        protokol_cevabi, kaynak = rag.protokole_sor("Kritik afet durumunda ne yapılmalı?")
        
        sms = f"ACİL DURUM: Bölgenizde {durum.lower()} saptanmıştır. Lütfen panik yapmadan gaz vanalarınızı kapatın ve toplanma alanına ilerleyin."
        rapor = f"Sensör Verisi: {kritik_veri} üzerinden tetiklenme alındı. Yapay zeka onay skoru: {skor:.2f}. Protokol: {protokol_cevabi}"
        
        ax, ay, az = kritik_veri
        
        # YENİ: Merkez üssünü dinamik simüle ediyoruz (Bölge etrafında rastgele)
        enlem = 40.7325 + random.uniform(-0.0080, 0.0080)
        boylam = 31.6136 + random.uniform(-0.0080, 0.0080)
        
        context = {
            'sensor_verisi': kritik_veri,
            'ax': ax, 'ay': ay, 'az': az,
            'durum': durum,
            'skor': round(skor, 2),
            'protokol': protokol_cevabi,
            'sms': sms,
            'rapor': rapor,
            'enlem': round(enlem, 6),  # Haritaya gidecek dinamik veri
            'boylam': round(boylam, 6) # Haritaya gidecek dinamik veri
        }
        return render(request, 'index.html', context)
    else:
        return render(request, 'index.html', {'durum': 'Normal'})

@csrf_exempt
def api_sensor_veri_al(request):
    if request.method == 'POST':
        try:
            gelen_veri = json.loads(request.body)
            ax = gelen_veri.get('ax', 0.0)
            ay = gelen_veri.get('ay', 0.0)
            az = gelen_veri.get('az', 0.0)
            kritik_veri = (ax, ay, az)
            durum, skor = yapay_zeka_siniflandirici(kritik_veri)
            rag = AfetRAGSistemi()
            protokol_cevabi, kaynak = rag.protokole_sor("Kritik afet durumunda ne yapılmalı?")
            return JsonResponse({
                'mesaj': 'Veri basariyla alindi ve ekosistem tetiklendi.',
                'sensor_verisi': kritik_veri,
                'durum': durum,
                'ai_skoru': skor,
                'otonom_emir': protokol_cevabi
            }, status=200)
        except Exception as e:
            return JsonResponse({'hata': str(e)}, status=400)
    return JsonResponse({'mesaj': 'Sadece POST istekleri kabul edilir.'}, status=405)