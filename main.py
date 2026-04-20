import re
from collections import Counter

def text_analyzer(matn):
    # So'zlar sonini hisoblash
    sozlar = re.findall(r'\b\w+\b', matn.lower())
    sozlar_soni = len(sozlar)

    # Jumlalar sonini hisoblash
    jumlalar = re.findall(r'[A-Z][^\.!\?]*[\.!\?]', matn)
    jumlalar_soni = len(jumlalar)

    # Eng uzun so'zni topish
    eng_uzung_soz = max(sozlar, key=len)

    # Eng ko'p uchraydigan so'zni topish
    sozlar_soni = Counter(sozlar)
    eng_ko'p_uchraydigan_soz = sozlar_soni.most_common(1)[0][0]

    # Flesch score hisoblash
    sozlar_soni = len(sozlar)
    jumlalar_soni = len(jumlalar)
    harflar_soni = sum(len(re.findall(r'\b\w+\b', matn.lower())))
    satr_soni = len(matn.split('\n'))
    oqish_qulayligi = 206.835 - 1.015 * (sozlar_soni / jumlalar_soni) - 84.6 * (harflar_soni / satr_soni)

    return {
        'sozlar_soni': sozlar_soni,
        'jumlalar_soni': jumlalar_soni,
        'eng_uzung_soz': eng_uzung_soz,
        'eng_ko'p_uchraydigan_soz': eng_ko'p_uchraydigan_soz,
        'oqish_qulayligi': oqish_qulayligi
    }

matn = "Matn berilganda: so'zlar soni, jumlalar soni, eng uzun so'z, eng ko'p uchraydigan so'z va o'qish qulayligi (Flesch score oddiy hisob).. Faqat va faqat tayyor, optimal va ishlashga qodir toza kodni bering."
print(text_analyzer(matn))
