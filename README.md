# Hibrit Gerçeklik ve Robotik Araştırma Laboratuvarı web sitesi

Site https://dryuemco.github.io adresinde yayınlanır. Sayfalar düz HTML'dir ve GitHub Pages bunları olduğu gibi sunar, sunucu tarafında derleme yoktur.

## İçerik güncelleme

Metinler `src/data/` klasöründeki YAML dosyalarındadır. Her kayıtta İngilizce (`en`) ve Türkçe (`tr`) alanı vardır.

| Dosya | İçerik |
| --- | --- |
| `site.yml` | Laboratuvar adı, adres, e-posta, sayfa listesi, arayüz metinleri |
| `home.yml` | Ana sayfa metni, araştırma konuları, ortaklar, haberler |
| `projects.yml` | Projeler ve ağlar |
| `publications.yml` | Yayınlar |
| `student_work.yml` | Öğrenci çalışmaları |
| `teaching.yml` | Dersler, her dersin kendi sayfası ve sunum listesi (PDF'ler `assets/slides/` klasöründedir) |
| `people.yml` | Profil, ekip ve donanım |
| `contact.yml` | Görüşme saati ve öğrenci adaylarına not |

Bir dosyayı değiştirdikten sonra sayfaları yeniden üretip değişikliği gönderin:

```
pip install jinja2 pyyaml
python3 src/build.py
git add -A
git commit -m "İçerik güncellendi"
git push
```

`src/build.py` HTML dosyalarını reponun kök klasörüne yazar. GitHub Pages bir iki dakika içinde yeni hali yayınlar.

## Notlar

- `site.yml` içindeki `noindex: true` ayarı siteyi arama motorlarına kapalı tutar. Site hazır olunca `false` yapıp sayfaları yeniden üretin.
- Öğrenci adı, fotoğrafı ya da yüzü görünen video yalnızca öğrencinin yazılı izniyle eklenir.
- Sunum PDF'lerine öğrenci adı, not listesi, sınav bilgisi ve kaynağı yazılmamış alıntı metin ya da görsel girmez.
- Fotoğrafları eklemeden önce küçültün ve içindeki konum ve cihaz bilgisini silin (`exiftool -all= foto.jpg`). Git silinen dosyaların geçmişini de sakladığı için yanlışlıkla eklenen bir görselin geçmişten de temizlenmesi gerekir.
- Font (Schibsted Grotesk) `assets/fonts` klasöründedir ve SIL Open Font License ile dağıtılır. Görseller `assets/img`, sessiz kısa videolar `assets/video` klasöründedir. Sitede dışarıdan yüklenen bir kaynak yoktur.
