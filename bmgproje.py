# -*- coding: utf-8 -*-
"""
Proje Adı: Python ile Otomatik HTML Sayfası Oluşturucu
Konu: Ağlar, İnternet ve HTML (5. Grup)
Açıklama: Bu program kullanıcıdan aldığı bilgileri bir HTML şablonuna yerleştirir
ve otomatik olarak bir web sayfası (index.html) oluşturur.
"""

def html_olusturucu():
    # 1. ADIM: Kullanıcıdan bilgileri konsol üzerinden alıyoruz 
    print("--- Web Sayfası Oluşturucuya Hoş Geldiniz ---")
    ad_soyad = input("Adınız ve Soyadınız nedir? ")
    biyografi = input("Kısa biyografiniz nedir? ")
    dersler_input = input("Aldığınız dersleri virgülle ayırarak yazınız (Örn: Matematik, Fizik, Python): ")

    # Virgülle ayrılan dersleri bir listeye çeviriyoruz
    ders_listesi = [ders.strip() for ders in dersler_input.split(",")]

    # 2. ADIM: HTML içinde kullanılacak liste öğelerini (<li>) oluşturuyoruz 
    liste_elemanlari = ""
    for ders in ders_listesi:
        liste_elemanlari += f"        <li>{ders}</li>\n"

    # 3. ADIM: HTML ve CSS şablonunu oluşturuyoruz 
    # Burada Python'un 'String' yeteneklerini kullanarak değişkenleri yerleştiriyoruz
    html_icerik = f"""<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>{ad_soyad} - Kişisel Sayfa</title>
    <style>
        /* Basit CSS Renklendirmesi */
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            background-color: #f4f4f9;
            color: #333;
            max-width: 800px;
            margin: 40px auto;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
        }}
        h3 {{
            color: #2980b9;
        }}
        .bio-section {{
            background: #fff;
            padding: 15px;
            border-left: 5px solid #3498db;
            margin: 20px 0;
        }}
        ul {{
            background: #e8f4f8;
            padding: 20px 40px;
            border-radius: 5px;
        }}
        li {{
            margin-bottom: 5px;
            font-weight: bold;
        }}
    </style>
</head>
<body>
    <h1>{ad_soyad}</h1>
    
    <div class="bio-section">
        <h3>Hakkımda (Biyografi)</h3>
        <p>{biyografi}</p>
    </div>

    <h3>Aldığım Dersler</h3>
    <ul>
{liste_elemanlari}    </ul>

    <footer style="margin-top: 30px; font-size: 0.8em; color: #777;">
        Bu sayfa Python programı tarafından otomatik olarak oluşturulmuştur.
    </footer>
</body>
</html>
"""

    # 4. ADIM: Dosya Yazma (File Write) işlemi 
    try:
        with open("index.html", "w", encoding="utf-8") as dosya:
            dosya.write(html_icerik)
        print("\n----------------------------------------------")
        print("BAŞARILI: 'index.html' dosyası oluşturuldu.")
        print("Klasörünüzdeki dosyayı tarayıcı ile açabilirsiniz.")
        print("----------------------------------------------")
    except Exception as e:
        print(f"Hata oluştu: {e}")

# Programı çalıştır
if __name__ == "__main__":
    html_olusturucu()