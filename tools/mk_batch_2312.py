"""Writes the 9 v3 specs for 23 Dec 2026 to 1 Jan 2027 (topics: backlog/topics-2026-12-23.md).
Every number below comes from the source named next to it; see each spec's "sources" list.
Cover art is set by tools/mkart_batch_2312.py afterwards (placeholder until then).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PH = 'design/v3/kit-demo.png'
TAGS = '#parentingindonesia'


def cover(chip, lines, big, unit, sub, series=None, ground='malam', art=None):
    c = {'type': 'cover_v3', 'ground': ground, 'chip': chip, 'big': big, 'big_unit': unit, 'lines': lines,
         'sub': sub, 'sub_top': 680, 'qfirst': True, 'accent': 1, 'art_top': 740, 'art_path': art or PH}
    if series:
        c['series_no'] = series
    return c


def close(when, nxt, pill, source):
    return {'type': 'close_v3', 'when': when, 'next': nxt, 'pill': pill, 'source': source, 'disclaimer': True}


POSTS = {}
ART_CHECK = {
    'v3-tidur-siang': 'Baby on its back on a flat mattress with a fitted sheet, nothing else in the bed (AAP safe sleep).',
    'v3-pesawat': 'No baby on a lap (AAP advises against lap travel). Baby only seen through a window.',
    'v3-kembang-api': 'Fireworks far in the sky, baby wears earmuffs.',
    'v3-jam-tidur': 'Sticker box-bayi-kelambu: baby on its back, empty crib, net outside (checked 14 Dec).',
    'v3-tes-tumit': 'Round plaster on the heel, where the sample is taken (Kemenkes).',
    'v3-jinjit': 'Toddler on tiptoe, arms out for balance.',
}

# 1. Demam, #PatokanUmur 03, Wed 23 Dec 19:00
src = 'Sumber: AAP HealthyChildren (Fever and Your Baby, When to Call the Pediatrician), IDAI (Okt 2026)'
POSTS['v3-demam-umur'] = dict(
    series='patokan', job='save', slot='2026-12-23T19:00:00+07:00', series_no='#PatokanUmur 03',
    tiktok_title='Demam berapa derajat harus ke dokter? Patokannya beda per umur',
    first_comment='Anakmu terakhir demam umur berapa? 👇',
    caption=('Anak dibilang demam kalau suhunya 38°C atau lebih. Tapi kapan harus ke dokter, patokannya beda per umur.\n\n'
             'Di bawah 3 bulan: 38°C atau lebih, langsung ke dokter, walau bayinya masih aktif dan mau nyusu (AAP, IDAI). '
             'Di bawah 2 tahun: telepon dokter kalau demamnya lebih dari 24 jam. 2 tahun ke atas: kalau lebih dari 3 hari (AAP).\n\n'
             'Umur berapa pun, langsung ke dokter kalau dia lemas banget, susah dibangunin, kejang, atau suhunya berulang kali di atas 40°C. '
             'Ukur pakai termometer ya, raba dahi nggak akurat.\n\n'
             'Anakmu terakhir demam umur berapa?\n\n' + src + '\n\n#demamanak #demambayi #kesehatananak ' + TAGS + ' #PatokanUmur'),
    slides=[
        cover('DEMAM · 0-3 TAHUN', ['Demam berapa °C', 'harus ke dokter?'], '38', '°C', 'Tapi patokannya beda per umur →', '#PatokanUmur 03'),
        {'type': 'ruler', 'title': 'Kapan ke dokter, beda per umur.', 'accent': 'beda per umur.', 'from': 0, 'to': 36, 'unit': 'bulan',
         'ticks': [0, 3, 24, 36],
         'bands': [{'from': 0, 'to': 3, 'label': 'Di bawah 3 bulan', 'sub': '38°C ke atas: langsung dokter', 'tone': 'terra'},
                   {'from': 3, 'to': 24, 'label': '3 bulan sampai 2 tahun', 'sub': 'lewat 24 jam: telepon dokter', 'tone': 'sun'},
                   {'from': 24, 'to': 36, 'label': '2 tahun ke atas', 'sub': 'lewat 3 hari: periksa', 'tone': 'sage'}],
         'source': 'Sumber: AAP HealthyChildren, IDAI'},
        {'type': 'split', 'title': 'Umur berapa pun, lihat juga kondisinya',
         'left': {'label': 'Bisa dipantau', 'items': ['Masih mau minum dan nyusu', 'Masih mau main di sela demam', 'Ukur pakai termometer, raba dahi nggak akurat']},
         'right': {'label': 'Langsung ke dokter', 'items': ['Lemas banget atau susah dibangunin', 'Kejang', 'Suhu berulang kali di atas 40°C', 'Tetap kelihatan sakit walau demamnya turun']},
         'note': 'Demam itu tanda badannya lagi lawan infeksi.'},
        close('BESOK MALAM', 'Bayi boleh naik pesawat umur berapa?', 'SIMPAN BUAT JAGA-JAGA',
              'Sumber: AAP HealthyChildren, Fever and Your Baby dan Fever: When to Call the Pediatrician. IDAI via ANTARA (12 Okt 2026).'),
    ],
    sources=['AAP HealthyChildren Fever and Your Baby: 3 months or younger with rectal temp 38.0 C or higher, call immediately.',
             'AAP When to Call the Pediatrician: younger than 3 months and 38.0 C; fever more than 24 hours in a child younger than 2; more than 3 days at 2 years or older; above 40 C repeatedly; looks very ill, unusually drowsy; seizure; still acts sick after fever comes down.',
             'AAP: feeling the forehead is not accurate, use a thermometer. Fever is a sign the body is fighting infection.',
             'IDAI (dr Piprim Basarah Yanuarso, ANTARA 12 Okt 2026): bayi di bawah 3 bulan 38 C atau lebih segera ke dokter walau masih aktif atau mau menyusu.'])

# 2. Pesawat, Thu 24 Dec 19:00
src = 'Sumber: AAP HealthyChildren (Flying with Baby, tips liburan), Mayo Clinic, aturan maskapai'
POSTS['v3-pesawat'] = dict(
    series=None, job='save', slot='2026-12-24T19:00:00+07:00',
    tiktok_title='Bayi boleh naik pesawat umur berapa? Paling cepat 7 hari, idealnya 2-3 bulan',
    first_comment='Anakmu pertama kali naik pesawat umur berapa? 👇',
    caption=('Libur akhir tahun mau terbang bawa bayi? Umumnya bayi sehat boleh naik pesawat mulai umur 7 hari (AAP). '
             'Garuda dan Citilink juga nggak nyaranin bayi di bawah 7 hari.\n\n'
             'Tapi idealnya tunggu sampai 2-3 bulan, karena bandara dan pesawat yang ramai bikin bayi kecil lebih gampang ketularan sakit (AAP). '
             'Bayi prematur atau punya masalah jantung dan paru, tanya dokter dulu.\n\n'
             'Biar telinganya nggak sakit, susui atau kasih minum pas pesawat naik dan mau turun (Mayo Clinic). Aturan tiap maskapai beda, cek lagi sebelum beli tiket.\n\n'
             'Anakmu pertama kali naik pesawat umur berapa?\n\n' + src + '\n\n#bayinaikpesawat #liburanbawabayi #nataru ' + TAGS),
    slides=[
        cover('NAIK PESAWAT · 0-6 BULAN', ['Naik pesawat,', 'bayi umur berapa?'], '7', 'hari', 'Itu paling cepat. Idealnya nanti dulu →'),
        {'type': 'ruler', 'title': 'Boleh dari 7 hari, idealnya 2-3 bulan.', 'accent': 'idealnya 2-3 bulan.', 'from': 0, 'to': 6, 'unit': 'bulan',
         'ticks': [0, 2, 3, 6],
         'bands': [{'from': 0, 'to': 0.25, 'label': 'Di bawah 7 hari', 'sub': 'nggak disarankan', 'tone': 'terra'},
                   {'from': 0.25, 'to': 2, 'label': '7 hari sampai 2 bulan', 'sub': 'boleh, rawan ketularan', 'tone': 'sun'},
                   {'from': 2, 'to': 6, 'label': '2-3 bulan ke atas', 'sub': 'saran AAP', 'tone': 'sage'}],
         'source': 'Sumber: AAP HealthyChildren, Garuda dan Citilink'},
        {'type': 'split', 'title': 'Biar terbangnya lebih tenang',
         'left': {'label': 'Pas terbang', 'items': ['Susui atau kasih minum pas naik dan mau turun', 'Pilih jam terbang pas jam tidurnya', 'Kalau bisa, pakai car seat di kursi sendiri']},
         'right': {'label': 'Tanya dokter dulu', 'items': ['Bayi lahir prematur', 'Punya masalah jantung atau paru', 'Maskapai minta surat sehat']},
         'note': 'Aturan tiap maskapai beda, cek sebelum beli tiket.'},
        close('MINGGU MALAM', 'Tepuk tangan dan dadah, umur berapa normalnya?', 'SIMPAN SEBELUM BELI TIKET',
              'Sumber: AAP HealthyChildren, Flying with Baby dan tips perjalanan liburan. Mayo Clinic, Air travel with infant. Aturan Garuda Indonesia dan Citilink.'),
    ],
    sources=['AAP HealthyChildren Flying with Baby: generally safe to fly when newborn is at least 7 days old; ideally wait until 2 to 3 months; crowded airports raise infection risk; lap is not recommended, car seat on own seat.',
             'AAP holiday travel tips: infants under 2 months especially vulnerable, most pediatricians do not recommend travel before then.',
             'Mayo Clinic: offer breast, bottle or pacifier during takeoff and start of landing; infants with heart or lung problems need clearance; premature babies check first.',
             'Garuda Indonesia and Citilink: babies under 7 days not recommended (theAsianparent, Popmama summaries of airline rules).'])

# 3. Tepuk tangan dan dadah, Sun 27 Dec 19:00
src = 'Sumber: CDC Milestones, MSD Manual, AAP'
POSTS['v3-dadah'] = dict(
    series=None, job='save', slot='2026-12-27T19:00:00+07:00',
    tiktok_title='Tepuk tangan dan dadah umur berapa? Kebanyakan bisa di 12 bulan',
    first_comment='Anakmu udah bisa dadah belum? Umur berapa? 👇',
    caption=('Dadah dan tepuk tangan itu termasuk patokan perkembangan, bukan cuma lucu-lucuan.\n\n'
             'Di umur 12 bulan, kebanyakan anak udah bisa dadah dan main tepuk tangan bareng kamu. Di 15 bulan, kebanyakan udah tepuk tangan sendiri pas lagi senang (CDC). '
             'Patokan CDC itu yang udah bisa dilakuin sekitar 3 dari 4 anak, jadi kalau anakmu belum, belum tentu telat.\n\n'
             'Cara ngajarinnya gampang: dadah tiap kamu pergi sambil bilang dadah, nyanyi sambil tepuk tangan. '
             'Kalau di 15 bulan belum dua-duanya, ceritain ke dokter pas kontrol.\n\n'
             'Anakmu udah bisa dadah belum?\n\n' + src + '\n\n#perkembanganbayi #milestonebayi #tumbuhkembang ' + TAGS),
    slides=[
        cover('SOSIAL · 6-15 BULAN', ['Kapan bisa dadah', 'dan tepuk tangan?'], '12', 'bulan', 'Kebanyakan udah bisa di sini →'),
        {'type': 'ruler', 'title': 'Belajar dulu, bisanya pelan-pelan.', 'accent': 'pelan-pelan.', 'from': 6, 'to': 18, 'unit': 'bulan',
         'ticks': [6, 9, 12, 15, 18],
         'bands': [{'from': 6, 'to': 12, 'label': 'Lagi belajar niru', 'sub': 'kamu contohin, dia coba', 'tone': 'sky'}],
         'pins': [{'at': 12, 'label': 'Dadah, main tepuk tangan', 'sub': 'kebanyakan anak udah bisa'},
                  {'at': 15, 'label': 'Tepuk tangan sendiri', 'sub': 'pas lagi senang'}],
         'source': 'Sumber: CDC Milestones, MSD Manual'},
        {'type': 'split', 'title': 'Cara ngajarin, dan kapan cerita ke dokter',
         'left': {'label': 'Ajarin', 'items': ['Dadah tiap kamu pergi, sambil bilang dadah', 'Nyanyi sambil tepuk tangan bareng', 'Puji tiap dia coba, walau belum pas']},
         'right': {'label': 'Obrolin sama dokter', 'items': ['15 bulan belum dadah dan belum tepuk tangan', 'Ada yang tadinya bisa, sekarang hilang']},
         'note': 'Patokan CDC itu yang udah bisa sekitar 3 dari 4 anak.'},
        close('SENIN MALAM', '#PatokanUmur 04: tidur siang berapa kali per umur?', 'SIMPAN BUAT CEK NANTI',
              'Sumber: CDC Learn the Signs, Act Early (milestones 9, 12, 15 bulan). MSD Manual, Developmental Milestones. AAP (skrining perkembangan 9, 18, 30 bulan).'),
    ],
    sources=['CDC milestones: by 12 months waves bye-bye and plays games like pat-a-cake; by 15 months claps when excited. CDC milestones are what most children (about 75%) can do by that age.',
             'CDC 9-month tips: teach your baby to wave bye-bye.',
             'MSD Manual table: 12 months claps hands and waves bye-bye.',
             'CDC: talk with the doctor if a child loses skills they once had; AAP recommends developmental screening at 9, 18 and 30 months.'])

# 4. Tidur siang, #PatokanUmur 04, Mon 28 Dec 19:00
src = 'Sumber: KidsHealth (Nemours), ParentData (data 15 ribu anak)'
POSTS['v3-tidur-siang'] = dict(
    series='patokan', job='save', slot='2026-12-28T19:00:00+07:00', series_no='#PatokanUmur 04',
    tiktok_title='Tidur siang berapa kali per umur? Dari 2-3 kali jadi 1 kali di 18 bulan',
    first_comment='Anakmu sekarang tidur siang berapa kali? 👇',
    caption=('Tidur siang itu makin lama makin jarang, dan itu normal.\n\n'
             'Umur 4-12 bulan, kebanyakan bayi tidur siang 2-3 kali (KidsHealth). Antara 12 dan 18 bulan, pelan-pelan pindah dari 2 kali ke 1 kali. '
             'Di data 15 ribu anak, di umur 13-18 bulan sekitar 4 dari 10 masih 2 kali (ParentData). Di 18 bulan, kebanyakan udah tinggal 1 kali.\n\n'
             'Yang bantu: jadwal tidur siang yang sama tiap hari, jangan terlalu dekat jam tidur malam. Kalau dia berhenti tidur siang, majuin jam tidur malamnya.\n\n'
             'Anakmu sekarang tidur siang berapa kali?\n\n' + src + '\n\n#tidursiang #jadwaltidurbayi #tidurbayi ' + TAGS + ' #PatokanUmur'),
    slides=[
        cover('TIDUR SIANG · 4-36 BULAN', ['Tidur siang', 'berapa kali?'], '18', 'bulan', 'kebanyakan tinggal 1 kali. Urutannya →', '#PatokanUmur 04'),
        {'type': 'ruler', 'title': 'Makin besar, makin jarang.', 'accent': 'makin jarang.', 'from': 4, 'to': 36, 'unit': 'bulan',
         'ticks': [4, 12, 18, 36],
         'bands': [{'from': 4, 'to': 12, 'label': '2-3 kali sehari', 'sub': 'umur 4-12 bulan', 'tone': 'sky'},
                   {'from': 12, 'to': 18, 'label': 'Pindah dari 2 ke 1 kali', 'sub': '4 dari 10 masih 2x', 'tone': 'sun'},
                   {'from': 18, 'to': 36, 'label': '1 kali sehari', 'sub': 'dari 18 bulan', 'tone': 'sage'}],
         'source': 'Sumber: KidsHealth, ParentData'},
        {'type': 'split', 'title': 'Biar pindahnya mulus',
         'left': {'label': 'Normal', 'items': ['Jumlahnya beda-beda tiap anak', 'Pindah ke 1 kali bisa kapan aja di 12-18 bulan']},
         'right': {'label': 'Yang bantu', 'items': ['Jam tidur siang yang sama tiap hari', 'Jangan terlalu dekat jam tidur malam', 'Berhenti tidur siang? Majuin jam tidur malam']},
         'note': 'Total jam tidur per umur? Itu #PatokanUmur 05.'},
        close('BESOK MALAM', 'Grafik berat badan di buku KIA, cara bacanya?', 'SIMPAN BUAT ATUR JADWAL',
              'Sumber: KidsHealth (Nemours), Naps. ParentData (Emily Oster), data jumlah tidur siang dari sekitar 15 ribu anak.'),
    ],
    sources=['KidsHealth (Nemours) Naps: infants 4 to 12 months, most have 2 to 3 daytime naps; young toddlers may still take two naps, most drop to one by 18 months; keep a consistent nap routine, naptimes not too close to bedtime; if a child gives up naps consider an earlier bedtime.',
             'ParentData (about 15,000 users): 10 to 12 months nearly all two naps; 13 to 18 months about 40% two naps; 19 to 24 months nearly all one nap.'])

# 5. KMS / grafik BB buku KIA, Tue 29 Dec 19:00
src = 'Sumber: Kemenkes, Buku KIA 2024 (Permenkes 2/2020 Standar Antropometri Anak)'
POSTS['v3-grafik-bb'] = dict(
    series=None, job='save', slot='2026-12-29T19:00:00+07:00',
    tiktok_title='Grafik berat badan di buku KIA, cara bacanya? Normal itu -2 SD sampai +1 SD',
    first_comment='Kamu biasa ngecek grafik di buku KIA nggak? 👇',
    caption=('Tiap timbang di posyandu, berat anakmu ditaruh sebagai titik di grafik buku KIA. Cara bacanya gini.\n\n'
             'Di Buku KIA 2024, berat badan normal itu kalau titiknya di antara garis -2 SD dan +1 SD. Di bawah -2 SD berarti berat badan kurang, di bawah -3 SD sangat kurang. '
             'Di atas +1 SD berarti risiko berat badan lebih.\n\n'
             'Satu titik aja belum cukup. Yang dilihat itu garis dari titik ke titik: naik ikut arah kurva atau nggak. Kalau titiknya keluar dari batas normal, atau garisnya mendatar dan turun, tanya petugas atau dokter.\n\n'
             'Kamu biasa ngecek grafik di buku KIA nggak?\n\n' + src + '\n\n#bukukia #kms #beratbadanbayi #posyandu ' + TAGS),
    slides=[
        cover('BUKU KIA · 0-5 TAHUN', ['Grafik BB di KIA,', 'cara bacanya?'], '-2', 'sampai +1 SD', 'Titik di sini berarti normal →'),
        {'type': 'ruler', 'title': 'Letak titiknya, artinya apa.', 'accent': 'artinya apa.', 'from': -4, 'to': 3, 'unit': 'SD',
         'ticks': [-3, -2, 1],
         'bands': [{'from': -4, 'to': -3, 'label': 'Sangat kurang', 'sub': 'di bawah -3 SD', 'tone': 'terra'},
                   {'from': -3, 'to': -2, 'label': 'Kurang', 'sub': '-3 sampai -2 SD', 'tone': 'sun'},
                   {'from': -2, 'to': 1, 'label': 'Normal', 'sub': '-2 sampai +1 SD', 'tone': 'sage'},
                   {'from': 1, 'to': 3, 'label': 'Risiko lebih', 'sub': 'di atas +1 SD', 'tone': 'sun'}],
         'source': 'Sumber: Kemenkes, Buku KIA 2024'},
        {'type': 'split', 'title': 'Yang dilihat itu garisnya',
         'left': {'label': 'Normal', 'items': ['Titiknya di antara -2 SD dan +1 SD', 'Garisnya naik ikut arah kurva']},
         'right': {'label': 'Tanya petugas atau dokter', 'items': ['Titik di bawah -2 SD atau di atas +1 SD', 'Garisnya mendatar atau turun']},
         'note': 'Grafik laki-laki dan perempuan beda, cek halamannya.'},
        close('BESOK MALAM', 'Kembang api tahun baru, aman buat telinga bayi?', 'SIMPAN BUAT KE POSYANDU',
              'Sumber: Kemenkes, Buku KIA 2024, grafik berat badan menurut umur 0-2 dan 2-5 tahun (Permenkes Nomor 2 Tahun 2020 tentang Standar Antropometri Anak).'),
    ],
    sources=['Buku KIA 2024 (kesprimkom.kemkes.go.id): Grafik Berat Badan Menurut Umur: < -3 SD berat badan sangat kurang; -3 SD sampai < -2 SD berat badan kurang; -2 SD sampai +1 SD berat badan normal; > +1 SD risiko berat badan lebih. Separate charts for boys and girls, 0-2 and 2-5 years; based on Permenkes 2/2020.',
             'Reading the trend (rising or not, a flat or falling line needs checking): KMS guidance summarised by Hellosehat, Alodokter.'])

# 6. Kembang api, Wed 30 Dec 19:00
src = 'Sumber: WHO via Boys Town National Research Hospital, Purdue University'
POSTS['v3-kembang-api'] = dict(
    series=None, job='send', slot='2026-12-30T19:00:00+07:00',
    tiktok_title='Kembang api tahun baru aman buat telinga bayi? Batas anak 120 dB',
    first_comment='Tahun baru nanti di rumah atau keluar? 👇',
    caption=('Kembang api itu cantik, tapi suaranya bisa 120 sampai 170 desibel (Purdue). Obrolan biasa cuma sekitar 60.\n\n'
             'WHO nyaranin suara hentakan buat anak nggak lewat 120 desibel, dewasa 140 (WHO, via Boys Town). '
             'Buat kembang api 170 desibel, anak baru aman di jarak sekitar 50-60 meter.\n\n'
             'Jadi kalau mau nonton, cari tempat yang jauh, atau pakai earmuff bayi. Bisa juga nonton dari dalam rumah dengan jendela ditutup. '
             'Kalau dia nangis atau tutup telinga, ajak menjauh.\n\n'
             'Tahun baru nanti di rumah atau keluar? Kirim ke yang tahun baruan bareng bayi.\n\n' + src + '\n\n#kembangapi #tahunbaru #telingabayi ' + TAGS),
    slides=[
        cover('TAHUN BARU · 0-3 TAHUN', ['Kembang api,', 'aman buat bayi?'], '120', 'dB', 'batas anak. Kembang api lewat →'),
        {'type': 'bars', 'title': 'Seberapa keras, dalam desibel:', 'min': 0, 'max': 180,
         'bars': [{'age': 'ngobrol', 'label': '60', 'value': 60, 'tone': 'sky'},
                  {'age': 'batas anak', 'label': '120', 'value': 120, 'tone': 'sage'},
                  {'age': 'batas dewasa', 'label': '140', 'value': 140, 'tone': 'sun'},
                  {'age': 'kembang api', 'label': '120-170', 'value': 170, 'tone': 'terra'}],
         'note': 'Batas anak dan dewasa itu untuk suara hentakan.',
         'source': 'Sumber: WHO via Boys Town, Purdue University'},
        {'type': 'split', 'title': 'Biar tetap seru, telinganya aman',
         'left': {'label': 'Yang bantu', 'items': ['Nonton dari jauh: 50-60 meter dari kembang api besar', 'Pakai earmuff bayi', 'Atau dari dalam rumah, jendela ditutup']},
         'right': {'label': 'Tanda kekerasan', 'items': ['Nangis atau tutup telinga: ajak menjauh', 'Habis itu kayak kurang dengar: cek ke dokter']},
         'note': 'Makin jauh, makin pelan suaranya.'},
        close('BESOK SIANG', 'Tes tumit bayi baru lahir, buat apa?', 'KIRIM KE GRUP KELUARGA',
              'Sumber: WHO (batas puncak 120 dB anak, 140 dB dewasa) via Boys Town National Research Hospital. Purdue University (kembang api 120-170 dB). CHLA.'),
    ],
    sources=['Boys Town National Research Hospital: WHO recommends adults not exposed to more than 140 dB peak, children 120 dB; a 170 dB firework needs 50 to 60 m for children; hearing protection encouraged.',
             'Purdue University: fireworks 120 to 170 dB, conversation about 60 dB; crying or covering ears can be a sign the noise is painful; distance is your friend.',
             'CHLA: decreased hearing after loud noise is a sign of noise-induced hearing loss.'])

# 7. SHK tes tumit, Thu 31 Dec 12:00
src = 'Sumber: Kemenkes (SHK), Permenkes 78/2014, ANTARA'
POSTS['v3-tes-tumit'] = dict(
    series=None, job='send', slot='2026-12-31T12:00:00+07:00',
    tiktok_title='Tes tumit bayi baru lahir (SHK) buat apa? Diambil di umur 48-72 jam',
    first_comment='Bayimu udah dites SHK belum? 👇',
    caption=('Tes tumit itu namanya SHK, skrining hipotiroid kongenital. Gunanya ngecek kekurangan hormon tiroid bawaan.\n\n'
             'Kebanyakan bayi yang kena nggak ada gejala di awal, makanya semua bayi yang lahir di Indonesia wajib dites (Kemenkes, 2022). '
             'Diambil 2-3 tetes darah dari tumit di umur 48-72 jam, paling lambat 2 minggu. Kalau ketemu, diobati sebelum umur 1 bulan biar tumbuh kembangnya baik.\n\n'
             'Hasilnya diperiksa di lab rujukan. Kalau ada yang perlu dicek ulang, faskes akan menghubungi kamu. Nggak dikabari biasanya artinya negatif.\n\n'
             'Bayimu udah dites SHK belum? Kirim juga ke teman yang lagi hamil.\n\n' + src + '\n\n#skrininghipotiroid #SHK #bayibarulahir #newborn ' + TAGS),
    slides=[
        cover('BAYI BARU LAHIR · 0-2 MINGGU', ['Tes tumit bayi,', 'buat apa?'], '48-72', 'jam', 'umur bayi waktu diambil. Gunanya →'),
        {'type': 'ruler', 'title': 'Dari tumit sampai hasil.', 'accent': 'sampai hasil.', 'from': 0, 'to': 30, 'unit': 'hari',
         'ticks': [0, 14, 30],
         'bands': [{'from': 2, 'to': 14, 'label': 'Diambil dari tumit', 'sub': 'umur 2-3 hari, maks 2 minggu', 'tone': 'sky'}],
         'pins': [{'at': 14, 'label': 'Positif? Dipanggil', 'sub': 'buat cek ulang'},
                  {'at': 30, 'label': 'Nggak dikabari', 'sub': 'biasanya artinya negatif'}],
         'source': 'Sumber: Kemenkes, ANTARA'},
        {'type': 'split', 'title': 'Kenapa semua bayi dites',
         'left': {'label': 'Gunanya', 'items': ['Ngecek kekurangan hormon tiroid bawaan', 'Kebanyakan nggak ada gejala di awal', 'Ketemu cepat, diobati sebelum 1 bulan']},
         'right': {'label': 'Yang kamu lakuin', 'items': ['Pastiin bayimu udah dites', 'Dipanggil tes ulang? Datang secepatnya']},
         'note': 'Wajib buat semua bayi lahir di Indonesia sejak 2022.'},
        close('NANTI MALAM', 'Jalan jinjit, normal sampai umur berapa?', 'KIRIM KE YANG LAGI HAMIL',
              'Sumber: Kemenkes, relaunching SHK (31 Agu 2022) dan 1,2 juta bayi sudah SHK (21 Jan 2024). Permenkes 78/2014. ANTARA (dr Faisal, RSUP Hasan Sadikin, 18 Sep 2023).'),
    ],
    sources=['Kemenkes 31 Aug 2022: all babies born in Indonesia must have SHK; sample from heel at 48 to 72 hours, maximum 2 weeks; most cases have no symptoms.',
             'Kemenkes 21 Jan 2024: 2 to 3 drops of heel blood at 48 to 72 hours.',
             'Kemenkes 8 Oct 2022: if found, treat in the golden period, under 1 month.',
             'ANTARA 18 Sep 2023, dr Faisal: lab has 7 days to test; positive babies prioritised and recalled for confirmation; not being contacted means negative; negative results told within about a month.'])

# 8. Jalan jinjit, Thu 31 Dec 19:00
src = 'Sumber: Mayo Clinic, AAOS OrthoInfo, Cleveland Clinic'
POSTS['v3-jinjit'] = dict(
    series=None, job='save', slot='2026-12-31T19:00:00+07:00',
    tiktok_title='Anak jalan jinjit, normal sampai umur berapa? Umumnya wajar di bawah 2 tahun',
    first_comment='Anakmu pernah jalan jinjit? Umur berapa? 👇',
    caption=('Anak yang baru belajar jalan sering jinjit, dan itu umumnya wajar. Kebanyakan berhenti sendiri dan mulai napak tumit dulu setelah umur 2 tahun (AAOS).\n\n'
             'Di umur 5,5 tahun, sekitar 2 dari 100 anak yang perkembangannya normal masih jinjit (Cleveland Clinic). Kebanyakan karena kebiasaan, dan selama tumbuh kembangnya sesuai umur, biasanya bukan masalah (Mayo Clinic).\n\n'
             'Obrolin sama dokter kalau masih jinjit terus setelah 2 tahun. Lebih cepat lagi kalau betis atau tumitnya kaku, susah napak, atau dia sering jatuh.\n\n'
             'Anakmu pernah jalan jinjit?\n\n' + src + '\n\n#jalanjinjit #anakbelajarjalan #tumbuhkembang ' + TAGS),
    slides=[
        cover('JALAN · 1-3 TAHUN', ['Jalan jinjit,', 'kapan perlu dicek?'], '2', 'tahun', 'di bawah itu umumnya wajar →'),
        {'type': 'ruler', 'title': 'Baru belajar jalan, sering jinjit.', 'accent': 'sering jinjit.', 'from': 1, 'to': 6, 'unit': 'tahun',
         'ticks': [1, 2, 3, 5.5],
         'bands': [{'from': 1, 'to': 2, 'label': 'Baru belajar jalan', 'sub': 'jinjit umumnya wajar', 'tone': 'sage'},
                   {'from': 2, 'to': 6, 'label': 'Masih jinjit terus', 'sub': 'obrolin sama dokter', 'tone': 'sun'}],
         'pins': [{'at': 5.5, 'label': '2 dari 100', 'sub': 'masih jinjit di 5,5 tahun'}],
         'source': 'Sumber: AAOS, Mayo Clinic, Cleveland Clinic'},
        {'type': 'split', 'title': 'Wajar, atau perlu dicek?',
         'left': {'label': 'Biasanya wajar', 'items': ['Baru mulai jalan', 'Bisa napak kalau diminta', 'Perkembangan lain sesuai umur']},
         'right': {'label': 'Ke dokter', 'items': ['Masih jinjit terus setelah 2 tahun', 'Betis atau tumit kaku, susah napak', 'Sering jatuh']},
         'note': 'Kebanyakan karena kebiasaan.'},
        close('BESOK MALAM', '#PatokanUmur 05: anak tidur berapa jam sehari?', 'SIMPAN BUAT CEK NANTI',
              'Sumber: Mayo Clinic, Toe walking in children. AAOS OrthoInfo, Toe Walking. Cleveland Clinic, Toe Walking.'),
    ],
    sources=['AAOS OrthoInfo: toe walking common in children learning to walk; after age 2 most outgrow it; most young toe walkers can walk flat-footed when asked.',
             'Mayo Clinic: still toe walking after 2, talk to the doctor; sooner with tight leg muscles, stiff Achilles tendon or lack of coordination; mostly habit, not a concern if growing and developing as expected.',
             'Cleveland Clinic: at age 5.5, 2% of typically developing children still toe walk.'])

# 9. Jam tidur total, #PatokanUmur 05, Fri 1 Jan 19:00
src = 'Sumber: American Academy of Sleep Medicine (didukung AAP), KidsHealth'
POSTS['v3-jam-tidur'] = dict(
    series='patokan', job='save', slot='2027-01-01T19:00:00+07:00', series_no='#PatokanUmur 05',
    tiktok_title='Anak tidur berapa jam sehari? Patokan per umur, tidur malam plus siang',
    first_comment='Anakmu sehari tidur berapa jam? 👇',
    caption=('Habis begadang tahun baru, saatnya balik ke jadwal. Ini patokan total tidur dalam 24 jam, tidur malam ditambah tidur siang.\n\n'
             'Bayi 0-3 bulan: 14-17 jam (KidsHealth). 4-12 bulan: 12-16 jam. 1-2 tahun: 11-14 jam. 3-5 tahun: 10-13 jam (AASM, didukung AAP).\n\n'
             'Angkanya rentang, tiap anak beda. Yang bantu: jam tidur yang sama tiap hari, dan rutinitas tenang sebelum tidur kayak lampu redup dan cerita.\n\n'
             'Anakmu sehari tidur berapa jam?\n\n' + src + '\n\n#jamtidurbayi #tidurbayi #rutinitastidur ' + TAGS + ' #PatokanUmur'),
    slides=[
        cover('TIDUR · 0-5 TAHUN', ['Tidur sehari,', 'berapa jam?'], '11-14', 'jam', 'buat 1-2 tahun. Umur lain di sini →', '#PatokanUmur 05'),
        {'type': 'bars', 'title': 'Total tidur per 24 jam, termasuk siang:', 'min': 0, 'max': 18,
         'bars': [{'age': '0-3 bln', 'label': '14-17', 'value': 15.5, 'tone': 'sky'},
                  {'age': '4-12 bln', 'label': '12-16', 'value': 14, 'tone': 'sage'},
                  {'age': '1-2 thn', 'label': '11-14', 'value': 12.5, 'tone': 'terra'},
                  {'age': '3-5 thn', 'label': '10-13', 'value': 11.5, 'tone': 'sun'}],
         'note': 'Dalam jam. Angkanya rentang, tiap anak beda.',
         'source': 'Sumber: AASM (didukung AAP), KidsHealth'},
        {'type': 'split', 'title': 'Resolusi tidur 2027',
         'left': {'label': 'Dihitung', 'items': ['Tidur malam plus tidur siang', 'Rentangnya lebar, tiap anak beda']},
         'right': {'label': 'Yang bantu', 'items': ['Jam tidur yang sama tiap hari', 'Lampu redup dan cerita sebelum tidur', 'Tidur siang jangan dekat jam tidur malam']},
         'note': 'Tidur siang per umur? Lihat #PatokanUmur 04.'},
        close('MINGGU DEPAN', 'Merangkak sampai umur berapa? Lagi kami siapin.', 'SIMPAN BUAT RESOLUSI',
              'Sumber: American Academy of Sleep Medicine, consensus statement 2016 (didukung AAP). KidsHealth (Nemours), Naps.'),
    ],
    sources=['AASM consensus (J Clin Sleep Med 2016), endorsed by AAP: 4 to 12 months 12 to 16 h per 24 h including naps; 1 to 2 years 11 to 14 h; 3 to 5 years 10 to 13 h.',
             'KidsHealth: infants 0 to 3 months 14 to 17 hours; consistent routine, dim lights, quiet story; naptimes not too close to bedtime.'])


def main():
    for slug, p in POSTS.items():
        spec = {'design': 'v3', 'series': p['series'], 'job': p['job'], 'disclaimer': True, 'slot': p['slot'],
                'tebar_post': None, 'tiktok_title': p['tiktok_title'], 'first_comment': p['first_comment'],
                'caption': p['caption'], 'slides': p['slides'], 'sources': [x.replace('; ', '. ') for x in p['sources']]}
        if p.get('series_no'):
            spec['series_no'] = p['series_no']
        art = ROOT / 'design/svg/kit' / f'{slug}-cover.png'
        if art.exists():
            spec['slides'][0]['art_path'] = f'design/svg/kit/{slug}-cover.png'
            spec['slides'][0]['art_check'] = ART_CHECK.get(slug, 'Kit drawing, no safety pose.')
        f = ROOT / 'posts' / f'{slug}.json'
        f.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + '\n')
        print(f.name, len(p['tiktok_title']), 'chars title')


if __name__ == '__main__':
    main()
