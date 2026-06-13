import matplotlib.pyplot as plt
import control as ct

# 1. Transfer Fonksiyonunun Tanımlanması
pay = [1]
payda = [1,6,11,6]

sistem = ct.tf(pay, payda)
print("Tanımlanan Sistem G(s):")
print(sistem)

# 2. Root Locus (Köklerin Yer Eğrisi) Çizimi
plt.figure(figsize=(8, 6))

# Hatanın çözümü: Fonksiyonu doğrudan çağırıyoruz, bir değişkene eşitlemiyoruz.
ct.root_locus(sistem, grid=True)

# Grafiği güzelleştirelim
plt.title('Sistemin Root Locus (Köklerin Yer Eğrisi) Grafiği')
plt.xlabel('Reel Eksen (Real)')
plt.ylabel('Sanal Eksen (Imaginary)')
plt.axhline(0, color='black', lw=1)
plt.axvline(0, color='black', lw=1)

# Grafiği ekranda göster
plt.show()