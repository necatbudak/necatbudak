![Necat Budak — İstanbul](./bosphorus.png)

[28 Eylül 2019’dan beri GitHub’da](https://github.com/necatbudak?tab=overview&from=2019-09-28&to=2019-12-31) · [English](./README.md)

Web güvenliği ve adli bilişimle ilgileniyorum. Uygulama günlüklerini incelerken ilk sorum şu oluyor. **Bu kayıtlarla neyi kanıtlayabiliriz?**

### Oturum iptal edildikten sonra mı dosya indirildi?

Web sunucusu indirme saatini `12:00:02 +03:00`, kimlik servisi ise oturumun iptal saatini `09:00:04 UTC` olarak kaydetmiş. İlk bakışta dosya neredeyse üç saat sonra indirilmiş gibi görünüyor.

[Python örneği](./timeline.py) üç sentetik kaydı UTC’ye çevirip sıralıyor.

```text
2026-04-12 08:59:58Z  auth  oturum açıldı
2026-04-12 09:00:02Z  web   rapor indirildi
2026-04-12 09:00:04Z  auth  oturum iptal edildi
```

İndirme kaydı iptalden **iki saniye önce** görünüyor. Olayların gerçek sırasını belirlemek için sunucuların saat farkını ve her servisin işlemin başında mı sonunda mı kayıt tuttuğunu kontrol ederim. Üç kaydın aynı oturuma ait olduğunu doğrulamak için de ortak bir oturum kimliği gerekir.

### Saat dilimini yok sayınca ne oluyor?

![Saat farkı matrisi ve UTC zaman çizelgesi](./offsets.png)

Her kare UTC−12 ile UTC+14 arasındaki iki tam saatlik ofsetin eşleşmesini gösteriyor. Turuncu karelerde saat dilimi bilgisi atıldığında olay sırası tersine dönüyor. UTC’ye dönüştürüldüğünde 729 eşleşmenin tamamı doğru sıralanıyor. Bu deney gerçek dünyadaki hata oranını ölçmüyor.

[Deneyin kodu](./clocks.py) · [Örnek senaryodaki üç şehri haritada gör](./clocks.geojson)

### Kendin dene

Python 3.9 veya üzeri yeterli. [Testler](./test_timeline.py) eksik saat dilimi bilgisini ve aynı ana denk gelen kayıtları da kapsıyor.

```sh
git clone https://github.com/necatbudak/necatbudak.git
cd necatbudak
python timeline.py
python clocks.py
python -m unittest
```
