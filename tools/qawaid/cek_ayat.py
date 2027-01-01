# Cocokkan huruf setiap ayat di data.txt dengan teks Al-Qur'an (api.alquran.cloud).
import json, re, os, urllib.request
d = json.load(urllib.request.urlopen('https://api.alquran.cloud/v1/quran/quran-simple-clean'))
def norm(s):
    s = re.sub('[\u064b-\u065f\u0670\u06d6-\u06ed\u0640. ]', '', s)
    return re.sub('[اأإآٱءؤئىي]', '', s)
Q = ''.join(norm(a['text']) for su in d['data']['surahs'] for a in su['ayahs'])
t = open(os.path.join(os.path.dirname(__file__), 'data.txt'), encoding='utf-8').read()
t = re.sub('‡\\d+‡', '', t)
ay = re.findall(r'\{([^}\n]*)\}?', t)
bad = [a for a in ay if norm(a) not in Q]
print(len(ay), 'kutipan ayat;', len(bad), 'tidak cocok'); print('\n'.join(bad))
