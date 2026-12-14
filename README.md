# Cloud Notes
Önizleme için ZIP dosyasını çıkarıp public/index.html dosyasını aç. Tasarım ve yazılar çevrimdışı çalışır.

## GitHub ve Cloudflare Pages
Bu klasörün içeriğini GitHub deposunun köküne koy. GitHub Actions kullanacaksan gizli .github/workflows/check.yml dosyasını da dahil et. Ücretsiz planın kullanım sınırlarını kontrol et.
Cloudflare Pages Git bağlantısında main dalını seç. Framework None, kök dizin depo kökü, build komutu python3 build.py && python3 check.py, çıktı dizini public.
İlk başarılı yayından sonra Pages projesinin Custom domains bölümüne devops.muratselcuk.com ekle. DNS ayarını panelde verilen hedefe göre doğrula. Canlı adresi HTTPS ile gizli pencerede aç. Ödev için yayının başarılı olduğunu gösteren paneli ve adres çubuğuyla birlikte canlı siteyi ayrı ayrı görüntüle. Hesap bilgilerini gizle.

## Haftalık yazı
sablon.txt dosyasını posts/09-yeni-konu.txt olarak kopyala. Her yeni yazıda numarayı bir artır. İlk üç satır başlık, kategori ve kısa özet, dördüncü satır yayın tarihidir. UTF-8 kullan. Her paragrafı ayrı satıra yaz. Diyagramda adımları | ile ayır. En yüksek numaralı yeni yazı öne çıkar. Gelecek tarihli yazılar da hemen görünür, taslakları posts dışında tut.
Yerelde Python 3.12 ile python build.py ve python check.py çalıştır veya Git entegrasyonu kurulduktan sonra değişikliği ana dala gönder. public içindeki HTML dosyaları yeniden üretilir. Kalıcı değişiklikleri kaynak dosyalarda yap.
