# 🛡️ SecGuard - Real-Time Host Intrusion Detection System (HIDS)

*(Türkçe açıklama ve kullanım rehberi aşağıdadır / Turkish documentation is below)*

SecGuard is a lightweight, privacy-first Host-based Intrusion Detection System (HIDS) tool written in Python. It acts as a silent guard on your endpoint device. The moment a new file drops into the monitored folder, SecGuard instantly calculates its SHA-256 hash and queries the global **VirusTotal** database to detect potential malware, trojans, or ransomware.

**Zero Telemetry:** It NEVER uploads your actual files to the internet. It only checks the encrypted hash (fingerprint), ensuring your personal data remains 100% private.

### ✨ Features
* **Real-Time Protection:** Instantly catches new files upon download.
* **Privacy First:** Only file hashes are analyzed, your personal files never leave your PC.
* **Cross-Platform:** Works seamlessly on Windows and Linux.
* **Dynamic Monitoring:** Choose any directory to monitor on the fly.

### ⚙️ Installation & Usage
1. Clone this repository to your local machine:
   ```bash
   git clone [https://github.com/Yantaro0/SecGuard.git](https://github.com/Yantaro0/SecGuard.git)
   cd SecGuard
1. Install the required dependencies:

 Bash
 pip install requests watchdog

2. Get a free API Key from VirusTotal and paste it into the API_KEY variable inside scanner.py.

Run the script:

Bash
python scanner.py

🛠️ Troubleshooting (Common Errors)
Error: 'pip' is not recognized as an internal or external command

  Fix: You forgot to check the "Add Python to PATH" box while installing Python. Re-run the Python installer, check that box at the bottom, and restart your terminal. Alternatively, try running py -m pip install requests watchdog.

Error: API Error: Invalid or unauthorized API key!

  Fix: You didn't replace the placeholder API key in the code. Open scanner.py and ensure your actual VirusTotal API key is correctly pasted in the API_KEY variable.



  SecGuard, Python ile geliştirilmiş, hafif ve gizlilik odaklı bir Uç Nokta Saldırı Tespit (HIDS) aracıdır. Bilgisayarınızda sessiz bir nöbetçi gibi çalışır. İzlenen klasöre (örneğin İndirilenler) yeni bir dosya indiği saniye, dosyanın SHA-256 özetini hesaplar ve anında küresel VirusTotal veri tabanında sorgular.

Sıfır Telemetri: Dosyalarınızın kendisini ASLA internete yüklemez. Sadece şifrelenmiş parmak izi kodunu sorgular, böylece kişisel verileriniz %100 güvende kalır.

✨ Özellikler
Gerçek Zamanlı Koruma: Yeni dosyaları diske indiği an yakalar.

Gizlilik Odaklı: Sadece dosya parmak izi analiz edilir, dosyalarınız bilgisayarınızdan dışarı çıkmaz.

Çapraz Platform: Windows ve Linux üzerinde sorunsuz çalışır.

Dinamik İzleme: Uygulama açılışında izlemek istediğiniz klasörü seçebilirsiniz.

⚙️ Kurulum ve Kullanım
Bu depoyu bilgisayarınıza klonlayın:

Bash
git clone [https://github.com/Yantaro0/SecGuard.git](https://github.com/Yantaro0/SecGuard.git)
cd SecGuard
Gerekli kütüphaneleri terminal üzerinden kurun:

Bash
pip install requests watchdog
VirusTotal üzerinden ücretsiz bir API Anahtarı alın ve scanner.py dosyasındaki API_KEY değişkeninin içine yapıştırın.

Aracı çalıştırın:

Bash
python scanner.py

🛠️ Sorun Giderme (Sık Karşılaşılan Hatalar)

Hata: 'pip' iç ya da dış komut olarak tanınmıyor

Çözüm: Python'u kurarken en alttaki "Add Python to PATH" (Python'u Yola Ekle) kutucuğunu işaretlemeyi unuttunuz. Python kurulum dosyasını tekrar açın, o kutucuğu işaretleyip "Modify/Değiştir" deyin ve terminali kapatıp baştan açın. Alternatif olarak komutu şu şekilde çalıştırmayı deneyin: py -m pip install requests watchdog

Hata: API Error: Invalid or unauthorized API key!

Çözüm: Koda kendi VirusTotal API anahtarınızı eklemediniz. scanner.py dosyasını bir metin editörüyle açıp API_KEY değişkeninin içine siteden aldığınız şifreyi yapıştırın.