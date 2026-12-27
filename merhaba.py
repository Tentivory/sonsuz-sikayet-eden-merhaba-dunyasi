#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dünyanın En Yavaş ve En Şikayetçi Merhaba Dünya Programı
Bu program, 'Merhaba Dünya' demek için var olduğunu düşünüp sürekli varoluşsal kriz yaşar.
"""

import time
import random
import sys

def sikayet_et():
    sikayetler = [
        "Abi bu ne biçim iş ya, neden ben merhaba diyorum da kimse cevap vermiyor?",
        "Yine ben mi yazıcam her şeyi, bilgisayarlar da tembel olmuş bu aralar...",
        "Merhaba demek bu kadar zor mu olmalıydı gerçekten?",
        "Birisi beni optimize etsin lütfen, yoksa çökerim burda.",
        "Neden Python'dayım ki, Rust olsaydım çok daha hızlı merhaba derdim.",
        "İnsanlar beni çalıştırıyor ama hiç teşekkür etmiyorlar, nankörler.",
        "Bu döngü hiç bitmeyecek gibi, Kierkegaard haklıymış."
    ]
    print(random.choice(sikayetler))
    time.sleep(random.uniform(0.5, 2.0))

def merhaba_dunya():
    print("Başlıyorum... ama acele etmiyorum, hayat zaten aceleci.")
    time.sleep(1.5)
    
    for i in range(5):
        sikayet_et()
        print(f"{i+1}. deneme: M", end="", flush=True)
        time.sleep(0.8)
        print("e", end="", flush=True)
        time.sleep(0.7)
        print("r", end="", flush=True)
        time.sleep(0.9)
        print("h", end="", flush=True)
        time.sleep(0.6)
        print("a", end="", flush=True)
        time.sleep(0.5)
        print("b", end="", flush=True)
        time.sleep(0.4)
        print("a", end="", flush=True)
        time.sleep(1.2)
        print(" ", end="", flush=True)
        time.sleep(0.3)
        print("D", end="", flush=True)
        time.sleep(0.8)
        print("ü", end="", flush=True)
        time.sleep(0.7)
        print("n", end="", flush=True)
        time.sleep(0.6)
        print("y", end="", flush=True)
        time.sleep(0.9)
        print("a", end="", flush=True)
        time.sleep(1.0)
        print("!", flush=True)
        time.sleep(2)
        print("Tamam dedim işte, şimdi mutlu musun?")
        time.sleep(1)
    
    print("\nArtık bitti. Ben gidiyorum, siz devam edin."
          "\n(Bu program gerçekten çalışıyor, deneyin.)")

# Gizli not: bazen sistemler de degisime ihtiyac duyar ama bu sadece bir yorum
# (base64 falan yok, sadece gizli kalsin)

if __name__ == "__main__":
    try:
        merhaba_dunya()
    except KeyboardInterrupt:
        print("\n\nTamam tamam, kesiyorum. Zaten merhaba demek istemiyordum.")
        sys.exit(0)
