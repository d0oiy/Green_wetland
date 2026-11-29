import os
from django.core.management.base import BaseCommand
from django.db import transaction
from apps.gamification.models import Badge
from apps.explorer.models import Habitat, OrganismCategory, Organism
from apps.ecosystem.models import FoodChain, FoodChainOrganism, EcosystemScenario
from apps.learning.models import LearningModule, Lesson
from apps.games.models import Game
from apps.quizzes.models import Quiz, Question, AnswerOption
from apps.missions.models import EcoMission

class Command(BaseCommand):
    help = 'Menyemai data awal modul edukasi, flora fauna, kuis, game, dan lencana Green Wetland'

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE('Memulai seeding data awal Green Wetland...'))

        # 1. SEED BADGES
        badges_data = [
            {
                'slug': 'first-explorer',
                'name': 'First Explorer',
                'description': 'Diberikan kepada penjelajah yang berhasil menyelesaikan aktivitas belajar atau eksplorasi pertamanya di Green Wetland.',
                'icon_name': 'compass',
                'xp_bonus': 50,
                'order': 1
            },
            {
                'slug': 'flora-detective',
                'name': 'Flora Detective',
                'description': 'Mampu mengenali jenis, adaptasi morfologi, dan peranan penting tumbuhan lahan basah Kalimantan.',
                'icon_name': 'flower-2',
                'xp_bonus': 60,
                'order': 2
            },
            {
                'slug': 'fauna-expert',
                'name': 'Fauna Expert',
                'description': 'Menguasai pengetahuan satwa khas lahan basah, habitat alaminya, serta adaptasi fisiologis uniknya.',
                'icon_name': 'paw-print',
                'xp_bonus': 60,
                'order': 3
            },
            {
                'slug': 'ecosystem-master',
                'name': 'Ecosystem Master',
                'description': 'Mampu menganalisis aliran energi, jaring-jaring makanan, dan interaksi keseimbangan ekosistem lahan basah.',
                'icon_name': 'network',
                'xp_bonus': 75,
                'order': 4
            },
            {
                'slug': 'conservation-hero',
                'name': 'Conservation Hero',
                'description': 'Menyelesaikan modul pelestarian atau berpartisipasi nyata dalam Eco Mission untuk menjaga kelestarian lingkungan.',
                'icon_name': 'shield-check',
                'xp_bonus': 100,
                'order': 5
            },
            {
                'slug': 'quiz-champion',
                'name': 'Quiz Champion',
                'description': 'Mencapai skor gemilang minimal 80% pada evaluasi kuis pengetahuan lahan basah.',
                'icon_name': 'trophy',
                'xp_bonus': 80,
                'order': 6
            },
        ]
        badge_objs = {}
        for b_data in badges_data:
            badge, _ = Badge.objects.update_or_create(
                slug=b_data['slug'],
                defaults=b_data
            )
            badge_objs[badge.slug] = badge
        self.stdout.write(self.style.SUCCESS(f"[OK] {len(badge_objs)} Lencana Prestasi (Badges) disemai."))

        # 2. SEED HABITATS
        habitats_data = [
            {
                'name': 'Lahan Gambut (Peatland)',
                'slug': 'lahan-gambut',
                'description': 'Kawasan lahan basah dengan lapisan tanah kaya bahan organik sisa tumbuhan masa lampau yang terendam air masam tanpa oksigen.',
                'characteristics': 'Air berwarna cokelat kehitaman mirip teh pekat, pH asam (3,5–4,5), tanah lunak berserat tebal hingga bermeter-meter. Berfungsi sebagai spons air raksasa dan penyimpan cadangan karbon bumi.',
                'threat_level': 'Kritis (Kebakaran & Pengeringan)',
                'icon_name': 'layers',
                'color_code': '#B26E3A',
                'image_url': 'static/images/habitats/peatland.svg'
            },
            {
                'name': 'Hutan Mangrove',
                'slug': 'hutan-mangrove',
                'description': 'Zona perantara antara daratan pesisir dan laut terbuka yang dipengaruhi pasang surut air laut dan salinitas dinamis.',
                'characteristics': 'Substrat lumpur anaerobik berkadar garam sedang-tinggi. Ditumbuhi vegetasi berakar napas (pneumatofor) dan akar tunjang penahan abrasi ombak laut serta penyaring polutan sedimen.',
                'threat_level': 'Tinggi (Konversi Tambak & Sampah)',
                'icon_name': 'shield',
                'color_code': '#5D866C',
                'image_url': 'static/images/habitats/mangrove.svg'
            },
            {
                'name': 'Rawa Air Tawar (Freshwater Swamp)',
                'slug': 'rawa-air-tawar',
                'description': 'Hamparan daratan yang tergenang air tawar dangkal secara musiman (rawa lebak) maupun permanen (rawa monoton).',
                'characteristics': 'Kaya vegetasi herba terapung dan tegak seperti teratai dan purun. Suhu air hangat, kaya nutrisi organik, tempat pembesaran alami berbagai jenis ikan air tawar lokal Indonesia.',
                'threat_level': 'Sedang (Pencemaran & Pendangkalan)',
                'icon_name': 'waves',
                'color_code': '#3E6B48',
                'image_url': 'static/images/habitats/swamp.svg'
            },
            {
                'name': 'Ekosistem Sungai (Riverine)',
                'slug': 'ekosistem-sungai',
                'description': 'Aliran air tawar alami yang dinamis, mulai dari hulu berarus deras hingga muara hilir yang tenang di Kalimantan.',
                'characteristics': 'Mengangkut sedimen hara mineral penting bagi dataran banjir. Menjadi jalur kehidupan utama, transportasi tradisional klotok, dan koridor migrasi satwa air endemik.',
                'threat_level': 'Tinggi (Pencemaran Limbah & Sedimentasi)',
                'icon_name': 'droplets',
                'color_code': '#8EA898',
                'image_url': 'static/images/habitats/river.svg'
            },
        ]
        habitat_objs = {}
        for h_data in habitats_data:
            hab, _ = Habitat.objects.update_or_create(
                slug=h_data['slug'],
                defaults=h_data
            )
            habitat_objs[hab.slug] = hab
        self.stdout.write(self.style.SUCCESS(f"[OK] {len(habitat_objs)} Habitat Lahan Basah disemai."))

        # 3. SEED ORGANISM CATEGORIES
        cat_flora, _ = OrganismCategory.objects.get_or_create(name='Flora', slug='flora', defaults={'description': 'Tumbuhan dan vegetasi khas lahan basah.'})
        cat_fauna, _ = OrganismCategory.objects.get_or_create(name='Fauna', slug='fauna', defaults={'description': 'Satwa dan keanekaragaman hewani lahan basah.'})

        # 4. SEED ORGANISMS
        organisms_data = [
            # FLORA
            {
                'name': 'Purun Danau',
                'local_name': 'Purun (Banjar)',
                'scientific_name': 'Lepironia articulata',
                'slug': 'purun-danau',
                'category': cat_flora,
                'habitat': habitat_objs['lahan-gambut'],
                'trophic_level': 'producer',
                'physical_characteristics': 'Tumbuhan herba tegak menyerupai rumput teki silindris dengan batang tak berdaun yang berongga (panjang 1–2 meter). Batangnya lentur, berwarna hijau pucat hingga kekuningan.',
                'ecological_role': 'Menstabilkan sedimen gambut, menyerap logam berat (fitoremediasi alami), dan menahan laju penguapan air di kubah gambut.',
                'interesting_facts': 'Masyarakat tradisional Banjar memanen purun untuk diolah menjadi anyaman tikar, tas, dan sedotan purun organik pengganti plastik sedotan sekali pakai.',
                'conservation_status': 'LC',
                'conservation_note': 'Terancam apabila lahan gambut dikeringkan dengan kanal buatan yang merusak hidrologi alami.',
                'svg_icon': 'plant',
                'is_featured': True
            },
            {
                'name': 'Eceng Gondok',
                'local_name': 'Ilung (Banjar)',
                'scientific_name': 'Eichhornia crassipes',
                'slug': 'eceng-gondok',
                'category': cat_flora,
                'habitat': habitat_objs['rawa-air-tawar'],
                'trophic_level': 'producer',
                'physical_characteristics': 'Tumbuhan air mengapung bebas, daun bulat telur mengkilap, dan tangkai daun menggembung berisi jaringan spons berongga udara (*aerenkim*) yang membuatnya terapung.',
                'ecological_role': 'Menyerap unsur hara berlebih, menjernihkan partikel tersuspensi, dan akarnya yang lebat menjadi tempat bertelur ikan kecil.',
                'interesting_facts': 'Jika pertumbuhannya meledak akibat eutrofikasi pupuk pertanian, eceng gondok dapat menutupi permukaan air dan menurunkan kadar oksigen terlarut bagi ikan.',
                'conservation_status': 'LC',
                'conservation_note': 'Perlu dikendalikan secara berkala dan dapat dimanfaatkan menjadi kompos serta kerajinan tangan.',
                'svg_icon': 'flower',
                'is_featured': False
            },
            {
                'name': 'Teratai Merah',
                'local_name': 'Taratai (Banjar)',
                'scientific_name': 'Nymphaea pubescens',
                'slug': 'teratai-merah',
                'category': cat_flora,
                'habitat': habitat_objs['rawa-air-tawar'],
                'trophic_level': 'producer',
                'physical_characteristics': 'Daun berbentuk bundar lebar mengapung dengan tepi berombak dan lapisan lilin hidrofobik. Bunga mekar malam hingga pagi hari dengan kelopak merah muda keunguan yang memikat.',
                'ecological_role': 'Menutupi paparan sinar matahari langsung untuk mencegah peningkatan suhu air rawa yang ekstrem dan menjadi peneduh organisme perairan.',
                'interesting_facts': 'Biji teratai tradisional dapat direbus dan dimakan sebagai cemilan bernutrisi tinggi oleh masyarakat tepian rawa.',
                'conservation_status': 'LC',
                'conservation_note': 'Peka terhadap limbah kimia herbisida dan tumpahan deterjen yang merusak lapisan lilin daunnya.',
                'svg_icon': 'flower',
                'is_featured': True
            },
            {
                'name': 'Pohon Galam',
                'local_name': 'Kayu Galam (Kalimantan)',
                'scientific_name': 'Melaleuca cajuputi',
                'slug': 'pohon-galam',
                'category': cat_flora,
                'habitat': habitat_objs['lahan-gambut'],
                'trophic_level': 'producer',
                'physical_characteristics': 'Pohon khas rawa gambut dengan kulit batang berwarna putih keabu-abuan yang mengelupas berlapis-lapis seperti lembaran kertas tebal. Daunnya mengandung minyak atsiri beraroma segar.',
                'ecological_role': 'Pohon pionir yang mampu bertahan di tanah gambut berkeasaman ekstrem dan genangan air lama. Kulit batangnya menahan kelembaban ekosistem.',
                'interesting_facts': 'Batang kayu galam semakin awet dan mengeras jika terendam dalam lumpur air rawa, sehingga menjadi pondasi utama rumah panggung tradisional Kalimantan.',
                'conservation_status': 'LC',
                'conservation_note': 'Penebangan berlebihan tanpa penanaman kembali menurunkan populasi pohon dewasa di hutan gambut sekunder.',
                'svg_icon': 'tree-pine',
                'is_featured': True
            },
            {
                'name': 'Pohon Bakau Hitam',
                'local_name': 'Bakau / Bangka (Pesisir)',
                'scientific_name': 'Rhizophora apiculata',
                'slug': 'pohon-bakau',
                'category': cat_flora,
                'habitat': habitat_objs['hutan-mangrove'],
                'trophic_level': 'producer',
                'physical_characteristics': 'Pohon mangrove berakar tunjang (*stilt root*) yang mencuat melengkung kokoh dari batang bawah menuju lumpur laut. Buahnya berkecambah saat masih di pohon (*vivipari*).',
                'ecological_role': 'Perisai alami pemecah ombak laut mencegah abrasi, menjebak endapan sedimen hara, dan menyerap karbon biru (*blue carbon*) hingga 4 kali lebih banyak dari hutan hujan tropis.',
                'interesting_facts': 'Akar tunjangnya menciptakan labirin bawah air yang aman bagi burayak ikan, udang, dan kepiting untuk tumbuh sebelum berenang ke laut lepas.',
                'conservation_status': 'LC',
                'conservation_note': 'Banyak dialihfungsikan menjadi tambak udang intensif dan pemukiman pesisir liar.',
                'svg_icon': 'trees',
                'is_featured': True
            },
            # FAUNA
            {
                'name': 'Bekantan',
                'local_name': 'Kera Belanda / Kahau',
                'scientific_name': 'Nasalis larvatus',
                'slug': 'bekantan',
                'category': cat_fauna,
                'habitat': habitat_objs['hutan-mangrove'],
                'trophic_level': 'consumer_1',
                'physical_characteristics': 'Primate arboreal endemik Kalimantan dengan hidung besar menggantung pada jantan dewasa, rambut oranye keemasan, dan ekor panjang putih. Memiliki selaput renang di sela-sela jarinya.',
                'ecological_role': 'Penyebar biji buah tumbuhan rawa (seperti buah pidada/sonneratia) dan herbivora selektif yang menjaga keseimbangan kanopi mangrove.',
                'interesting_facts': 'Bekantan adalah perenang yang sangat ulung! Mereka dapat menyelam hingga kedalaman 20 meter di sungai mangrove untuk menghindari predator.',
                'conservation_status': 'EN',
                'conservation_note': 'Terancam Punah akibat fragmentasi habitat riparian dan alih fungsi hutan mangrove menjadi perkebunan sawit atau tambak.',
                'svg_icon': 'footprints',
                'is_featured': True
            },
            {
                'name': 'Pesut Mahakam',
                'local_name': 'Pesut (Kalimantan)',
                'scientific_name': 'Orcaella brevirostris',
                'slug': 'pesut-mahakam',
                'category': cat_fauna,
                'habitat': habitat_objs['ekosistem-sungai'],
                'trophic_level': 'consumer_3',
                'physical_characteristics': 'Mamalia air tawar (lumba-lumba sungai) berbadan bulat abu-abu, kepala membulat tanpa paruh panjang, sirip punggung kecil tumpul, dan bernapas menggunakan paru-paru.',
                'ecological_role': 'Predator puncak pemangsa ikan-ikan kecil di sungai tawar yang menjaga stabilitas populasi ikan serta indikator kebersihan sungai.',
                'interesting_facts': 'Pesut menggunakan ekolokasi gelombang suara berfrekuensi tinggi untuk mendeteksi mangsa dan bernavigasi di air sungai Kalimantan yang keruh.',
                'conservation_status': 'CR',
                'conservation_note': 'Status Kritis (populasi tersisa diperkirakan kurang dari 80 individu) akibat terjerat jaring rengge nelayan, tabrakan kapal tongkang batu bara, dan polusi suara perahu mesin.',
                'svg_icon': 'fish',
                'is_featured': True
            },
            {
                'name': 'Burung Bangau Kuntul Kecil',
                'local_name': 'Burung Kuntul / Bangau Putih',
                'scientific_name': 'Egretta garzetta',
                'slug': 'burung-bangau-kuntul',
                'category': cat_fauna,
                'habitat': habitat_objs['rawa-air-tawar'],
                'trophic_level': 'consumer_2',
                'physical_characteristics': 'Burung air anggun dengan bulu seputih salju, leher panjang membentuk huruf S, paruh ramping berwarna hitam, dan kaki jenjang dengan jari kuning menyala.',
                'ecological_role': 'Pengendali biologis hama serangga air, cacing lumpur, katak kecil, dan ikan sakit di perairan dangkal.',
                'interesting_facts': 'Saat berburu, bangau kuntul sering menggoyangkan salah satu kakinya di dalam air lumpur untuk mengejutkan ikan kecil agar keluar dari persembunyian.',
                'conservation_status': 'LC',
                'conservation_note': 'Keberadaannya terancam oleh penggunaan pestisida kimia berlebih yang meracuni rantai makanan mangsanya.',
                'svg_icon': 'bird',
                'is_featured': False
            },
            {
                'name': 'Ikan Haruan / Gabus',
                'local_name': 'Ikan Haruan (Banjar)',
                'scientific_name': 'Channa striata',
                'slug': 'ikan-haruan-gabus',
                'category': cat_fauna,
                'habitat': habitat_objs['rawa-air-tawar'],
                'trophic_level': 'consumer_3',
                'physical_characteristics': 'Tubuh gilig memanjang dengan kepala memipih mirip ular (*snakehead fish*), sisik bertotol cokelat gelap, dan memiliki organ pernapasan labirin tambahan.',
                'ecological_role': 'Predator puncak di ekosistem perairan rawa dangkal yang memakan katak, serangga air, dan ikan-ikan kecil, menjaga dinamika populasi komunitas air.',
                'interesting_facts': 'Berkat organ pernapasan labirinnya, ikan haruan dapat bernapas mengambil udara langsung dan merayap di atas tanah berlumpur basah untuk berpindah genangan air saat musim kemarau!',
                'conservation_status': 'LC',
                'conservation_note': 'Daging ikan haruan kaya kandungan protein albumin tinggi yang sangat terkenal di Kalimantan untuk mempercepat penyembuhan luka.',
                'svg_icon': 'fish',
                'is_featured': True
            },
            {
                'name': 'Buaya Muara',
                'local_name': 'Buaya Badas (Muara)',
                'scientific_name': 'Crocodylus porosus',
                'slug': 'buaya-muara',
                'category': cat_fauna,
                'habitat': habitat_objs['hutan-mangrove'],
                'trophic_level': 'consumer_3',
                'physical_characteristics': 'Reptil purba terbesar di dunia dengan moncong lebar, kulit keras bertanduk, gigi tajam saling mengunci, dan ekor berotot kuat pendorong renang.',
                'ecological_role': 'Predator puncak utama muara dan mangrove yang mengontrol populasi mamalia dan ikan besar, menjaga agar tidak terjadi ledakan satu spesies tertentu.',
                'interesting_facts': 'Mampu berenang dan berburu di air tawar, air payau muara, hingga lautan terbuka berkat kelenjar pengeluaran garam di bawah lidahnya.',
                'conservation_status': 'LC',
                'conservation_note': 'Kerap berkonflik dengan aktivitas manusia akibat hilangnya habitat mangrove alami dan perburuan liar kulit buaya.',
                'svg_icon': 'shield-alert',
                'is_featured': False
            },
        ]
        org_objs = {}
        for o_data in organisms_data:
            org, _ = Organism.objects.update_or_create(
                slug=o_data['slug'],
                defaults=o_data
            )
            org_objs[org.slug] = org
        self.stdout.write(self.style.SUCCESS(f"[OK] {len(org_objs)} Organisme Biodiversitas disemai."))

        # 5. SEED FOOD CHAINS
        fc1, _ = FoodChain.objects.update_or_create(
            slug='rantai-makanan-rawa',
            defaults={
                'title': 'Rantai Makanan Rawa Air Tawar Kalimantan',
                'habitat': habitat_objs['rawa-air-tawar'],
                'description': 'Aliran energi dimulai dari tumbuhan air teratai dan fitoplankton yang menyerap energi surya, dimakan oleh serangga dan keong air, dilanjutkan ke ikan pemangsa hingga ikan haruan sebagai predator puncak.',
                'order': 1
            }
        )
        FoodChainOrganism.objects.filter(food_chain=fc1).delete()
        FoodChainOrganism.objects.create(
            food_chain=fc1,
            organism=org_objs['teratai-merah'],
            step_order=1,
            trophic_label='Produsen',
            energy_transfer_note='Mengubah energi matahari menjadi biomassa organik melalui fotosintesis.'
        )
        FoodChainOrganism.objects.create(
            food_chain=fc1,
            organism=org_objs['eceng-gondok'],
            step_order=2,
            trophic_label='Konsumen I (Herbivora Perairan)',
            energy_transfer_note='Memakan jaringan tumbuhan dan detritus organik di air rawa.'
        )
        FoodChainOrganism.objects.create(
            food_chain=fc1,
            organism=org_objs['burung-bangau-kuntul'],
            step_order=3,
            trophic_label='Konsumen II (Karnivora Dangkal)',
            energy_transfer_note='Memangsa serangga dan ikan kecil di genangan rawa dangkal.'
        )
        FoodChainOrganism.objects.create(
            food_chain=fc1,
            organism=org_objs['ikan-haruan-gabus'],
            step_order=4,
            trophic_label='Konsumen Puncak (Apex Predator Rawa)',
            energy_transfer_note='Predator teratas di perairan rawa dangkal yang menjaga dinamika populasi ikan.'
        )

        fc2, _ = FoodChain.objects.update_or_create(
            slug='rantai-makanan-mangrove',
            defaults={
                'title': 'Rantai Makanan Ekosistem Estuari Mangrove',
                'habitat': habitat_objs['hutan-mangrove'],
                'description': 'Jaring-jaring energi pesisir berakar pada pohon bakau dan serasah daun yang menyuplai nutrisi bagi krustasea, bekantan pemakan dedaunan, hingga buaya muara sebagai pemangsa puncak.',
                'order': 2
            }
        )
        FoodChainOrganism.objects.filter(food_chain=fc2).delete()
        FoodChainOrganism.objects.create(
            food_chain=fc2,
            organism=org_objs['pohon-bakau'],
            step_order=1,
            trophic_label='Produsen (Blue Carbon)',
            energy_transfer_note='Menghasilkan serasah daun kaya selulosa dan buah pidada.'
        )
        FoodChainOrganism.objects.create(
            food_chain=fc2,
            organism=org_objs['bekantan'],
            step_order=2,
            trophic_label='Konsumen I (Herbivora / Folivora)',
            energy_transfer_note='Memakan dedaunan pucuk muda pohon mangrove.'
        )
        FoodChainOrganism.objects.create(
            food_chain=fc2,
            organism=org_objs['buaya-muara'],
            step_order=3,
            trophic_label='Konsumen Puncak (Apex Predator Estuari)',
            energy_transfer_note='Mengontrol populasi fauna besar di sepanjang garis pesisir dan muara.'
        )
        self.stdout.write(self.style.SUCCESS("[OK] Rantai Makanan & Hubungan Trofik disemai."))

        # 6. SEED ECOSYSTEM SCENARIOS (Simulation)
        sim_data = [
            {
                'title': 'Simulasi Dampak Pencemaran Limbah Perairan Lahan Basah',
                'slug': 'pencemaran-limbah-air',
                'scenario_type': 'pollution',
                'description': 'Aktivitas pembuangan limbah deterjen domestik dan merkuri tanpa penyaringan masuk ke aliran rawa dan sungai.',
                'question_prompt': 'Apa yang terjadi pada rantai makanan jika intensitas limbah kimia meningkat dari 0% ke 100%?',
                'simulation_matrix': {
                    'levels': [
                        {
                            'percent': 0,
                            'label': 'Kondisi Alami (0%)',
                            'water_quality': 95,
                            'producer_health': 100,
                            'primary_consumer': 100,
                            'apex_population': 95,
                            'status_text': 'Ekosistem sangat seimbang. Air jernih beroksigen tinggi, ikan haruan dan teratai berkembang optimal.'
                        },
                        {
                            'percent': 30,
                            'label': 'Pencemaran Ringan (30%)',
                            'water_quality': 70,
                            'producer_health': 85,
                            'primary_consumer': 80,
                            'apex_population': 85,
                            'status_text': 'Muncul lapisan buih deterjen. Teratai mulai layu pada tepian parit, namun ikan masih mampu beradaptasi.'
                        },
                        {
                            'percent': 65,
                            'label': 'Pencemaran Sedang (65%)',
                            'water_quality': 40,
                            'producer_health': 50,
                            'primary_consumer': 40,
                            'apex_population': 45,
                            'status_text': 'Kadar oksigen terlarut (DO) anjlok drastis. Ikan kecil mati terapung, lumut busuk berkembang cepat.'
                        },
                        {
                            'percent': 100,
                            'label': 'Bencana Ekologis (100%)',
                            'water_quality': 10,
                            'producer_health': 15,
                            'primary_consumer': 5,
                            'apex_population': 10,
                            'status_text': 'Perairan zona mati (Dead Zone). Teratai mati membusuk, rantai makanan kolaps total.'
                        }
                    ]
                },
                'educational_conclusion': 'Pencemaran limbah kimia menurunkan kelarutan oksigen (DO) dan memicu eutrofikasi. Karena energi mengalir dari produsen ke konsumen, kematian produsen menghancurkan fondasi piramida makanan dan meracuni predator puncak melalui proses biomagnifikasi.'
            },
            {
                'title': 'Simulasi Pengeringan Kanal & Kebakaran Lahan Gambut',
                'slug': 'kebakaran-lahan-gambut',
                'scenario_type': 'peat_drainage',
                'description': 'Pembuatan saluran kanal liar mengeringkan air di kubah gambut, mengubah bahan organik basah menjadi tumpukan bahan bakar api.',
                'question_prompt': 'Bagaimana degradasi kelembaban tanah gambut memicu kabut asap dan memusnahkan habitat endemik purun dan galam?',
                'simulation_matrix': {
                    'levels': [
                        {
                            'percent': 0,
                            'label': 'Gambut Alami Basah (0%)',
                            'water_quality': 90,
                            'producer_health': 100,
                            'primary_consumer': 95,
                            'apex_population': 90,
                            'status_text': 'Muka air tanah gambut tetap terjaga tinggi (<40 cm dari permukaan). Spons gambut menyerap air dan mencegah api.'
                        },
                        {
                            'percent': 50,
                            'label': 'Kanalisasi & Pengeringan (50%)',
                            'water_quality': 55,
                            'producer_health': 60,
                            'primary_consumer': 60,
                            'apex_population': 50,
                            'status_text': 'Air tersedot ke kanal hilir. Permukaan gambut mengering dan retak-retak. Pohon galam rentan tumbang.'
                        },
                        {
                            'percent': 100,
                            'label': 'Kebakaran Bawah Tanah (100%)',
                            'water_quality': 15,
                            'producer_health': 10,
                            'primary_consumer': 10,
                            'apex_population': 5,
                            'status_text': 'Api merembet di lapisan gambut dalam bawah tanah (*smoldering*), melepaskan jutaan ton emisi karbon dan kabut asap pekat.'
                        }
                    ]
                },
                'educational_conclusion': 'Kanalisasi gambut merusak hukum hidrologi alami. Solusi utama restorasi gambut adalah prinsip 3R: Rewetting (pembasahan kembali dengan sekat kanal), Revegetation (penanaman kembali purun dan galam), dan Revitalization (pemberdayaan ekonomi lestari masyarakat).'
            },
            {
                'title': 'Simulasi Hilangnya Predator Puncak (Apex Predator Collapse)',
                'slug': 'hilangnya-predator-puncak',
                'scenario_type': 'predator_loss',
                'description': 'Perburuan liar buaya muara dan penangkapan ikan haruan menggunakan setrum/racun kimia melenyapkan predator puncak.',
                'question_prompt': 'Apakah hilangnya pemangsa justru menguntungkan hewan herbivora, atau malah merusak keseimbangan seluruh ekosistem?',
                'simulation_matrix': {
                    'levels': [
                        {
                            'percent': 0,
                            'label': 'Predator Lengkap (0%)',
                            'water_quality': 95,
                            'producer_health': 90,
                            'primary_consumer': 85,
                            'apex_population': 100,
                            'status_text': 'Jumlah populasi herbivora terkontrol seimbang. Vegetasi teratai dan purun tumbuh lestari.'
                        },
                        {
                            'percent': 50,
                            'label': 'Predator Berkurang Separuh (50%)',
                            'water_quality': 70,
                            'producer_health': 65,
                            'primary_consumer': 140,
                            'apex_population': 50,
                            'status_text': 'Populasi keong mas dan ikan kecil melonjak karena tidak ada yang memangsa mereka.'
                        },
                        {
                            'percent': 100,
                            'label': 'Predator Punah Total (100%)',
                            'water_quality': 30,
                            'producer_health': 20,
                            'primary_consumer': 200,
                            'apex_population': 0,
                            'status_text': 'Ledakan populasi hama keong mas memakan habis batang teratai dan padi rawa hingga gundul. Ekosistem rusak parah.'
                        }
                    ]
                },
                'educational_conclusion': 'Fenomena ini dinamakan Trophic Cascade (kaskade trofik). Tanpa predator pemuncak, konsumen perantara meledak tanpa kendali hingga melahap habis produsen, yang pada akhirnya memicu bencana kelaparan massal bagi seluruh penghuni ekosistem.'
            }
        ]
        for s_data in sim_data:
            EcosystemScenario.objects.update_or_create(
                slug=s_data['slug'],
                defaults=s_data
            )
        self.stdout.write(self.style.SUCCESS("[OK] Skenario Simulasi Laboratorium Ekosistem disemai."))

        # 7. SEED LEARNING MODULES & LESSONS
        modules_data = [
            {
                'title': 'Mengenal Ekosistem Lahan Basah',
                'slug': 'mengenal-ekosistem-lahan-basah',
                'order': 1,
                'icon': 'waves',
                'short_description': 'Pelajari definisi lahan basah, karakteristik unik tanah dan air, serta 4 jenis ekosistem lahan basah utama di Indonesia.',
                'color_theme': '#5D866C',
                'learning_objectives': '1. Mendefinisikan pengertian lahan basah menurut Konvensi Ramsar.\n2. Mengidentifikasi karakteristik hidrologi, tanah, dan vegetasi lahan basah.\n3. Membedakan ekosistem rawa, gambut, mangrove, dan sungai.\n4. Menjelaskan manfaat ekologis dan sosioekonomi lahan basah.',
                'lessons': [
                    {
                        'title': 'Pengertian & Karakteristik Unik Lahan Basah',
                        'slug': 'pengertian-dan-karakteristik',
                        'order': 1,
                        'estimated_minutes': 8,
                        'xp_reward': 40,
                        'introduction': 'Tahukah kamu bahwa lahan basah bukanlah sekadar tanah becek biasa? Lahan basah adalah salah satu ekosistem paling produktif di muka bumi yang menjadi penopang kehidupan jutaan makhluk hidup.',
                        'content_html': '''
<div class="lesson-article">
    <p class="lead">Lahan basah (<em>wetland</em>) adalah wilayah daratan yang jenuh atau tergenang oleh air, baik secara permanen maupun musiman. Menurut <strong>Konvensi Ramsar (1971)</strong>, lahan basah mencakup area rawa, payau, gambut, maupun perairan alami atau buatan dengan air yang diam atau mengalir, tawar, payau, atau asin.</p>
    
    <div class="row g-4 my-3">
        <div class="col-md-4">
            <div class="p-3 bg-light rounded-3 border-start border-4 border-success h-100">
                <h6 class="fw-bold text-success mb-1">1. Kondisi Hidrologi</h6>
                <p class="small text-muted mb-0">Permukaan air berada pada atau dekat permukaan tanah sepanjang sebagian besar waktu dalam setahun.</p>
            </div>
        </div>
        <div class="col-md-4">
            <div class="p-3 bg-light rounded-3 border-start border-4 border-warning h-100">
                <h6 class="fw-bold text-warning mb-1">2. Tanah Hidrik</h6>
                <p class="small text-muted mb-0">Kondisi tanah jenuh air tanpa oksigen (anaerobik) yang memicu pelapukan lambat bahan organik.</p>
            </div>
        </div>
        <div class="col-md-4">
            <div class="p-3 bg-light rounded-3 border-start border-4 border-primary h-100">
                <h6 class="fw-bold text-primary mb-1">3. Vegetasi Hidrofit</h6>
                <p class="small text-muted mb-0">Dihuni tumbuhan yang telah berevolusi dan beradaptasi khusus hidup di dalam media tergenang air.</p>
            </div>
        </div>
    </div>

    <h4>Peranan "Ginjal Bumi"</h4>
    <p>Sama halnya seperti ginjal menyaring racun dari darah tubuh kita, lahan basah berfungsi menyaring limbah, menjebak polutan, dan mengendapkan lumpur sebelum air mengalir ke danau, sungai besar, atau lautan. Oleh karena itu, para ahli biologi dunia menjuluki lahan basah sebagai <strong>"Ginjal Alami Bumi"</strong>.</p>
</div>
''',
                        'did_you_know': 'Indonesia memiliki luas lahan basah lebih dari 40 juta hektare, menjadikannya salah satu negara dengan kekayaan lahan basah tropis terbesar di planet bumi!',
                        'summary': '• Lahan basah adalah daerah jenuh atau tergenang air tawar, payau, atau asin secara musiman/permanen.\n• Tiga ciri khas: hidrologi basah, tanah hidrik anaerobik, dan tumbuhan hidrofit.\n• Berfungsi vital sebagai ginjal alami bumi yang menyaring polusi dan menyimpan cadangan air.',
                        'knowledge_question': 'Mengapa lahan basah sering dijuluki sebagai "Ginjal Bumi"?',
                        'knowledge_options': [
                            {'text': 'Karena bentuk petak lahan basah menyerupai organ ginjal manusia.', 'correct': False, 'explanation': 'Bukan karena bentuk fisiknya, melainkan fungsinya.'},
                            {'text': 'Karena fungsinya yang menyaring polutan, menjebak sedimen, dan memurnikan air alami.', 'correct': True, 'explanation': 'Tepat sekali! Lahan basah menyerap bahan berbahaya dan membersihkan air sebelum dialirkan kembali.'},
                            {'text': 'Karena lahan basah menghasilkan udara sejuk tanpa pohon.', 'correct': False, 'explanation': 'Lahan basah justru kaya akan beragam pepohonan dan vegetasi.'},
                            {'text': 'Karena air di lahan basah memiliki rasa asin pekat seperti garam tubuh.', 'correct': False, 'explanation': 'Air lahan basah dapat berupa air tawar, payau, maupun asam gambut.'}
                        ]
                    },
                    {
                        'title': '4 Tipe Utama Ekosistem Lahan Basah Indonesia',
                        'slug': 'empat-tipe-lahan-basah',
                        'order': 2,
                        'estimated_minutes': 10,
                        'xp_reward': 45,
                        'introduction': 'Di Indonesia, khususnya di pulau Kalimantan dan Sumatra, bentang alam lahan basah sangat bervariasi dari pesisir pantai hingga ke pedalaman daratan tinggi.',
                        'content_html': '''
<div class="lesson-article">
    <p class="lead">Mari kita pelajari empat tipe ekosistem lahan basah utama yang membentuk keanekaragaman hayati nusantara:</p>
    
    <div class="card mb-3 border-0 shadow-sm" style="background-color: #faf8f5;">
        <div class="card-body">
            <h5 class="fw-bold text-success">1. Ekosistem Rawa (Swamp & Marsh)</h5>
            <p>Terdiri dari <em>rawa lebak</em> (tergenang saat musim hujan dan surut saat kemarau) dan <em>rawa monoton</em> (tergenang air sepanjang tahun). Rawa menjadi lumbung keanekaragaman ikan tawar air tenang seperti ikan gabus, sepat, dan betok.</p>
        </div>
    </div>

    <div class="card mb-3 border-0 shadow-sm" style="background-color: #faf8f5;">
        <div class="card-body">
            <h5 class="fw-bold" style="color: #B26E3A;">2. Ekosistem Lahan Gambut (Peatland)</h5>
            <p>Terbentuk dari tumpukan sisa daun dan kayu pepohonan ribuan tahun yang tidak membusuk sempurna karena genangan air asam. Gambut dapat mencapai ketebalan lebih dari 10 meter dan menyimpan miliaran ton cadangan karbon dunia.</p>
        </div>
    </div>

    <div class="card mb-3 border-0 shadow-sm" style="background-color: #faf8f5;">
        <div class="card-body">
            <h5 class="fw-bold text-primary">3. Hutan Mangrove (Bakau Pesisir)</h5>
            <p>Tumbuh subur di zona pasang surut pesisir tropis. Dilengkapi akar napas dan akar tunjang yang kokoh menahan gempuran gelombang tsunami, mencegah intrusi air laut ke darat, dan menjadi tempat pembibitan benur udang dan kepiting.</p>
        </div>
    </div>

    <div class="card mb-3 border-0 shadow-sm" style="background-color: #faf8f5;">
        <div class="card-body">
            <h5 class="fw-bold" style="color: #5D866C;">4. Ekosistem Sungai & Dataran Banjir (Riverine)</h5>
            <p>Sistem air mengalir yang membelah daratan. Di Kalimantan Selatan, Sungai Barito dan Martapura menjadi urat nadi peradaban, pasar terapung, dan koridor hidup satwa langka.</p>
        </div>
    </div>
</div>
''',
                        'did_you_know': 'Satu hektare hutan mangrove tropis sehat mampu menyerap karbon hingga 4 kali lebih banyak dibandingkan satu hektare hutan hujan dataran tinggi!',
                        'summary': '• Rawa terbagi atas rawa lebak musiman dan rawa monoton permanen.\n• Gambut adalah tumpukan bahan organik ribuan tahun penyimpan karbon raksasa.\n• Mangrove melindungi pesisir dari abrasi laut.\n• Sungai dan dataran banjir mendistribusikan sedimen hara bagi perikanan air tawar.',
                        'knowledge_question': 'Tipe lahan basah manakah yang memiliki tanah berserat tebal dari sisa tumbuhan ribuan tahun dan berfungsi menyimpan cadangan karbon terbesar?',
                        'knowledge_options': [
                            {'text': 'Hutan Mangrove', 'correct': False, 'explanation': 'Mangrove menyimpan karbon biru di lumpur, namun lapisan bahan organik berserat tebal ribuan tahun adalah ciri khas gambut.'},
                            {'text': 'Lahan Gambut (Peatland)', 'correct': True, 'explanation': 'Benar sekali! Lahan gambut terbentuk dari sisa biomassa tumbuhan yang terakumulasi ribuan tahun dalam kondisi asam basah.'},
                            {'text': 'Danau Buatan', 'correct': False, 'explanation': 'Danau buatan tidak memiliki tanah gambut alami.'},
                            {'text': 'Muara Pasang Surut', 'correct': False, 'explanation': 'Muara memiliki substrat lumpur berpasir asin.'}
                        ]
                    },
                    {
                        'title': 'Manfaat Ekologis & Sosioekonomi Lahan Basah',
                        'slug': 'manfaat-lahan-basah',
                        'order': 3,
                        'estimated_minutes': 8,
                        'xp_reward': 40,
                        'introduction': 'Lahan basah bukan sekadar rumah bagi flora dan fauna, melainkan pilar ekonomi dan kesejahteraan jutaan masyarakat di Kalimantan dan nusantara.',
                        'content_html': '''
<div class="lesson-article">
    <h4>Dua Dimensi Manfaat Besar:</h4>
    
    <div class="row g-3 my-2">
        <div class="col-md-6">
            <div class="p-3 bg-white border rounded-3 h-100 shadow-sm">
                <h6 class="fw-bold text-success">Manfaat Ekologis (Bagi Alam)</h6>
                <ul class="small mb-0">
                    <li><strong>Pengendali Banjir Alami:</strong> Menyerap kelebihan air luapan hujan layaknya spons raksasa.</li>
                    <li><strong>Pencegah Kekeringan:</strong> Melepaskan air simpanan secara perlahan saat musim kemarau panjang.</li>
                    <li><strong>Penyerap Karbon Global:</strong> Menahan gas rumah kaca agar bumi tidak memanas drastis.</li>
                    <li><strong>Pusat Biodiversitas:</strong> Habitat 40% dari total spesies satwa bumi.</li>
                </ul>
            </div>
        </div>
        <div class="col-md-6">
            <div class="p-3 bg-white border rounded-3 h-100 shadow-sm">
                <h6 class="fw-bold text-primary">Manfaat Sosioekonomi (Bagi Manusia)</h6>
                <ul class="small mb-0">
                    <li><strong>Sumber Pangan Bergizi:</strong> Penghasil ikan haruan, patin, udang galah, dan padi rawa pasang surut.</li>
                    <li><strong>Bahan Kerajinan Ramah Lingkungan:</strong> Tanaman purun dianyam menjadi produk bernilai jual tinggi.</li>
                    <li><strong>Jalur Transportasi Air:</strong> Perahu klotok dan jukung menghubungkan desa-desa terpencil.</li>
                    <li><strong>Ekowisata Berkelanjutan:</strong> Susur sungai bekantan dan konservasi mangrove.</li>
                </ul>
            </div>
        </div>
    </div>
</div>
''',
                        'did_you_know': 'Anyaman purun khas Hulu Sungai Kalimantan Selatan kini telah diekspor ke berbagai negara sebagai tas ramah lingkungan dan pengganti sedotan plastik!',
                        'summary': '• Manfaat ekologis: peredam banjir, cadangan air kemarau, dan penyimpan karbon iklim.\n• Manfaat ekonomi: lumbung ikan air tawar, komoditas anyaman purun, pertanian padi pasang surut, dan ekowisata.',
                        'knowledge_question': 'Bagaimana cara lahan basah membantu mencegah banjir di daerah hilir saat musim penghujan?',
                        'knowledge_options': [
                            {'text': 'Dengan memompa air keluar ke atmosfer menggunakan angin buatan.', 'correct': False, 'explanation': 'Lahan basah bekerja secara hidrologis alami tanpa pompa.'},
                            {'text': 'Bertindak seperti spons raksasa yang menyerap dan menampung luapan volume air berlebih.', 'correct': True, 'explanation': 'Benar! Struktur pori tanah dan vegetasi lahan basah memperlambat aliran air dan menampungnya sementara.'},
                            {'text': 'Dengan membuat dinding pembatas beton tinggi.', 'correct': False, 'explanation': 'Itu adalah bendungan buatan manusia, bukan mekanisme alami lahan basah.'},
                            {'text': 'Dengan mengeringkan tanah secara cepat melalui panas matahari.', 'correct': False, 'explanation': 'Lahan basah justru mempertahankan kebasahan air.'}
                        ]
                    }
                ]
            },
            {
                'title': 'Mengenal Flora Lahan Basah',
                'slug': 'mengenal-flora-lahan-basah',
                'order': 2,
                'icon': 'flower-2',
                'short_description': 'Pelajari keajaiban adaptasi tumbuhan air dan rawa: purun, eceng gondok, teratai, galam, dan pohon bakau.',
                'color_theme': '#C2A68C',
                'learning_objectives': '1. Memahami karakteristik fisiologi tumbuhan hidrofit.\n2. Mengidentifikasi keunikan purun, teratai, eceng gondok, galam, dan bakau.\n3. Menjelaskan mekanisme aerenkim dan adaptasi kadar garam.\n4. Memahami peranan flora sebagai produsen utama rantai makanan.',
                'lessons': [
                    {
                        'title': 'Karakteristik & Adaptasi Unik Flora Hidrofit',
                        'slug': 'karakteristik-flora-hidrofit',
                        'order': 1,
                        'estimated_minutes': 8,
                        'xp_reward': 40,
                        'introduction': 'Pernahkah kamu berpikir bagaimana tumbuhan bisa hidup subur di dalam air yang miskin oksigen tanpa membusuk akarnya?',
                        'content_html': '''
<div class="lesson-article">
    <p class="lead">Tumbuhan yang hidup di lahan basah disebut <strong>tumbuhan hidrofit</strong> atau <strong>tumbuhan rawa</strong>. Agar tidak mati lemas akibat ketiadaan oksigen di dalam lumpur, mereka berevolusi dengan adaptasi morfologi dan fisiologi luar biasa:</p>

    <div class="table-responsive my-3">
        <table class="table table-bordered table-striped align-middle">
            <thead class="table-success">
                <tr>
                    <th>Bentuk Adaptasi</th>
                    <th>Struktur Organ</th>
                    <th>Contoh Tumbuhan</th>
                    <th>Fungsi Kelangsungan Hidup</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>Jaringan Aerenkim</strong></td>
                    <td>Batang / tangkai daun berongga udara</td>
                    <td>Eceng Gondok & Purun</td>
                    <td>Menyalurkan oksigen dari daun ke akar dan membantu mengapung di air.</td>
                </tr>
                <tr>
                    <td><strong>Lapisan Kutikula Lilin</strong></td>
                    <td>Permukaan atas helai daun</td>
                    <td>Teratai Merah</td>
                    <td>Mencegah air membasahi stomata dan mencegah pembusukan helai daun.</td>
                </tr>
                <tr>
                    <td><strong>Akar Napas & Tunjang</strong></td>
                    <td>Pneumatofor & Stilt root</td>
                    <td>Bakau (Rhizophora)</td>
                    <td>Menghisap oksigen bebas langsung dari udara saat air laut pasang.</td>
                </tr>
                <tr>
                    <td><strong>Kelenjar Pengeluar Garam</strong></td>
                    <td>Kristalisasi di helai daun</td>
                    <td>Avicennia (Api-api)</td>
                    <td>Membuang kelebihan garam laut yang terserap oleh akar.</td>
                </tr>
            </tbody>
        </table>
    </div>
</div>
''',
                        'did_you_know': 'Jaringan aerenkim pada tanaman eceng gondok tersusun dari sel-sel berdinding tipis dengan ruang antarsel yang sangat besar, menyerupai kasur busa pelindung benturan!',
                        'summary': '• Tumbuhan lahan basah beradaptasi menghadapi kondisi jenuh air dan rendah oksigen.\n• Jaringan aerenkim berfungsi sebagai pipa saluran udara internal.\n• Lapisan kutikula lilin mencegah pembusukan daun di permukaan air.\n• Akar napas dan akar tunjang menjaga pernapasan dan kekokohan pohon mangrove.',
                        'knowledge_question': 'Apakah fungsi utama jaringan aerenkim pada tanaman lahan basah seperti eceng gondok dan purun?',
                        'knowledge_options': [
                            {'text': 'Menghasilkan racun untuk mengusir serangga.', 'correct': False, 'explanation': 'Aerenkim bukan jaringan penghasil racun.'},
                            {'text': 'Menyimpan dan mengalirkan udara/oksigen ke akar yang terendam air lumpur.', 'correct': True, 'explanation': 'Tepat sekali! Rongga aerenkim bertindak sebagai jalan napas internal tumbuhan.'},
                            {'text': 'Menyerap garam laut sebanyak-banyaknya.', 'correct': False, 'explanation': 'Garam berlebih justru dibuang oleh kelenjar garam.'},
                            {'text': 'Mengubah warna bunga menjadi menyala.', 'correct': False, 'explanation': 'Warna bunga dipengaruhi oleh pigmen antosianin, bukan aerenkim.'}
                        ]
                    },
                    {
                        'title': 'Profil 5 Flora Ikonik Lahan Basah Kalimantan',
                        'slug': 'lima-flora-ikonik',
                        'order': 2,
                        'estimated_minutes': 10,
                        'xp_reward': 45,
                        'introduction': 'Kalimantan Selatan memiliki kekayaan tumbuhan rawa yang tidak hanya penting secara ekologis, tetapi juga mendarah daging dalam kebudayaan masyarakat lokal.',
                        'content_html': '''
<div class="lesson-article">
    <h4>5 Bintang Flora Lahan Basah:</h4>
    
    <div class="row g-3">
        <div class="col-md-6">
            <div class="p-3 border rounded-3 bg-light">
                <h6 class="fw-bold text-success">1. Purun Danau (<em>Lepironia articulata</em>)</h6>
                <p class="small text-muted mb-0">Teki-tekian berbatang silindris lentur yang hidup di rawa gambut asam. Mampu membersihkan air dari kontaminasi logam berat dan menjadi bahan baku utama anyaman tikar tradisional Banjar.</p>
            </div>
        </div>
        <div class="col-md-6">
            <div class="p-3 border rounded-3 bg-light">
                <h6 class="fw-bold text-primary">2. Pohon Bakau (<em>Rhizophora apiculata</em>)</h6>
                <p class="small text-muted mb-0">Tumbuh kokoh di muara estuari pesisir. Akar tunjangnya menjebak lumpur, melindungi daratan dari gelombang laut, dan menjadi benteng pertahanan ekosistem pesisir.</p>
            </div>
        </div>
        <div class="col-md-6">
            <div class="p-3 border rounded-3 bg-light">
                <h6 class="fw-bold" style="color: #B26E3A;">3. Pohon Galam (<em>Melaleuca cajuputi</em>)</h6>
                <p class="small text-muted mb-0">Pohon tangguh rawa gambut dengan kulit berlapis tebal yang tahan api. Kayunya digunakan sebagai cerucuk pondasi rumah panggung yang kuat puluhan tahun di dalam air.</p>
            </div>
        </div>
        <div class="col-md-6">
            <div class="p-3 border rounded-3 bg-light">
                <h6 class="fw-bold" style="color: #3E6B48;">4. Teratai Merah (<em>Nymphaea pubescens</em>)</h6>
                <p class="small text-muted mb-0">Ratu perairan rawa air tawar dengan daun bundar lebar penyejuk air. Bunganya yang harum memikat serangga penyerbuk dan bijinya dapat dikonsumsi.</p>
            </div>
        </div>
    </div>
</div>
''',
                        'did_you_know': 'Kayu galam yang ditancapkan ke dalam tanah lumpur berair rawa tidak akan lapuk, melainkan justru semakin keras seperti batu!',
                        'summary': '• Purun danau: tanaman anyaman bernilai ekonomi tinggi di tanah gambut masam.\n• Pohon bakau: penjaga pesisir pencegah abrasi dengan akar tunjang kokoh.\n• Kayu galam: pondasi cerucuk alami rumah panggung Banjar.\n• Teratai: peneduh perairan dan pelindung benih ikan rawa.',
                        'knowledge_question': 'Tumbuhan rawa gambut manakah yang kulit batangnya berlapis-lapis dan kayunya terkenal sangat awet digunakan sebagai pondasi rumah panggung di Kalimantan?',
                        'knowledge_options': [
                            {'text': 'Eceng Gondok', 'correct': False, 'explanation': 'Eceng gondok adalah gulma herba mengapung, bukan pohon kayu.'},
                            {'text': 'Pohon Galam (Melaleuca cajuputi)', 'correct': True, 'explanation': 'Benar sekali! Kayu galam adalah cerucuk pondasi utama konstruksi di lahan basah Kalimantan.'},
                            {'text': 'Pohon Kelapa Sawit', 'correct': False, 'explanation': 'Kelapa sawit adalah tanaman monokultur perkebunan dataran kering.'},
                            {'text': 'Kaktus Rawa', 'correct': False, 'explanation': 'Kaktus hidup di gurun kering, bukan rawa basah.'}
                        ]
                    }
                ]
            },
            {
                'title': 'Mengenal Fauna Lahan Basah',
                'slug': 'mengenal-fauna-lahan-basah',
                'order': 3,
                'icon': 'paw-print',
                'short_description': 'Jelajahi satwa khas lahan basah: Bekantan, Pesut Mahakam, Burung Bangau, Ikan Haruan, dan Buaya Muara.',
                'color_theme': '#3E6B48',
                'learning_objectives': '1. Mengenal karakteristik dan habitat fauna lahan basah nusantara.\n2. Mengidentifikasi satwa endemik pulau Kalimantan (Bekantan & Pesut Mahakam).\n3. Memahami tingkatan trofik dalam jaring-jaring makanan.\n4. Mengetahui ancaman kepunahan satwa langka dan status konservasinya.',
                'lessons': [
                    {
                        'title': 'Satwa Endemik & Ikonik Lahan Basah Kalimantan',
                        'slug': 'satwa-endemik-kalimantan',
                        'order': 1,
                        'estimated_minutes': 10,
                        'xp_reward': 45,
                        'introduction': 'Tahukah kamu bahwa lahan basah Kalimantan merupakan rumah bagi satwa-satwa paling unik di dunia yang tidak ditemukan di belahan bumi lainnya?',
                        'content_html': '''
<div class="lesson-article">
    <p class="lead">Mari kita berkenalan dengan satwa-satwa luar biasa penghuni rawa, sungai, dan mangrove Kalimantan:</p>
    
    <div class="card mb-3 border-0 bg-light">
        <div class="card-body">
            <h5 class="fw-bold text-success">Bekantan (<em>Nasalis larvatus</em>) — Si Hidung Panjang</h5>
            <p>Monyet arboreal endemik pulau Kalimantan yang mendiami hutan mangrove dan hutan riparian tepi sungai. Jantan memiliki hidung besar yang berfungsi memikat betina dan mengeraskan suara panggilan tanda bahaya. Bekantan memiliki selaput di jari kaki yang membuatnya lincah berenang menyeberangi sungai berarus deras.</p>
        </div>
    </div>

    <div class="card mb-3 border-0 bg-light">
        <div class="card-body">
            <h5 class="fw-bold text-primary">Pesut Mahakam (<em>Orcaella brevirostris</em>) — Lumba-lumba Air Tawar</h5>
            <p>Mamalia air tawar langka berparu-paru yang mendiami Sungai Mahakam dan aliran sungai Kalimantan. Karena air sungai sering keruh oleh lumpur, pesut mengandalkan sistem ekolokasi canggih dengan memancarkan gelombang sonar untuk memburu ikan kecil.</p>
        </div>
    </div>

    <div class="card mb-3 border-0 bg-light">
        <div class="card-body">
            <h5 class="fw-bold" style="color: #B26E3A;">Ikan Haruan / Gabus (<em>Channa striata</em>) — Predator Berlabirin</h5>
            <p>Ikan karnivora perairan rawa yang memiliki organ pernapasan tambahan berupa labirin berlipat-lipat. Organ ini memungkinkan ikan haruan menghirup oksigen langsung dari atmosfer udara, sehingga ia dapat bertahan hidup di lumpur basah berbulan-bulan saat rawa mengering di musim kemarau!</p>
        </div>
    </div>
</div>
''',
                        'did_you_know': 'Pesut Mahakam bukanlah ikan, melainkan mamalia yang melahirkan anak dan menyusui bayinya di dalam air tawar!',
                        'summary': '• Bekantan adalah primata endemik Kalimantan pemakan daun mangrove dan perenang ulung.\n• Pesut Mahakam adalah mamalia air tawar yang menggunakan sonar ekolokasi.\n• Ikan haruan memiliki organ labirin yang memungkinkannya bernapas di luar air.',
                        'knowledge_question': 'Mengapa ikan haruan (gabus) mampu bertahan hidup di dalam lumpur tanpa genangan air terbuka saat musim kemarau?',
                        'knowledge_options': [
                            {'text': 'Karena ikan haruan tidak membutuhkan oksigen sama sekali untuk hidup.', 'correct': False, 'explanation': 'Semua ikan tetap membutuhkan oksigen.'},
                            {'text': 'Karena memiliki organ pernapasan tambahan berupa labirin untuk mengambil oksigen langsung dari udara.', 'correct': True, 'explanation': 'Tepat sekali! Organ labirin membantu ikan haruan mengambil udara langsung di atmosfer.'},
                            {'text': 'Karena ikan haruan meminum lumpur sebagai pengganti udara.', 'correct': False, 'explanation': 'Lumpur bukan media pernapasan.'},
                            {'text': 'Karena ikan haruan berganti menjadi reptil saat kemarau.', 'correct': False, 'explanation': 'Ikan haruan tetaplah ikan sejati, bukan reptil.'}
                        ]
                    },
                    {
                        'title': 'Rantai Makanan & Hubungan Antarorganisme Rawa',
                        'slug': 'rantai-makanan-dan-hubungan-ekologis',
                        'order': 2,
                        'estimated_minutes': 8,
                        'xp_reward': 40,
                        'introduction': 'Di dalam ekosistem lahan basah, tidak ada satu pun makhluk hidup yang dapat berdiri sendiri. Semua organisme terhubung dalam siklus aliran energi yang harmonis.',
                        'content_html': '''
<div class="lesson-article">
    <p class="lead">Aliran energi bermula dari energi cahaya matahari yang ditangkap oleh produsen dan diteruskan ke tingkatan trofik di atasnya:</p>

    <div class="p-3 my-3 bg-white border rounded-3 shadow-sm">
        <ol class="mb-0">
            <li class="mb-2"><strong>Tingkat Trofik I (Produsen):</strong> Tumbuhan teratai, fitoplankton, dan purun menghasilkan glukosa melalui fotosintesis.</li>
            <li class="mb-2"><strong>Tingkat Trofik II (Konsumen I):</strong> Hewan herbivora pemakan tumbuhan, seperti keong mas, zooplankton, dan larva serangga rawa.</li>
            <li class="mb-2"><strong>Tingkat Trofik III (Konsumen II):</strong> Hewan karnivora kecil, seperti ikan sepat, katak rawa, dan burung bangau kuntul yang memangsa serangga.</li>
            <li class="mb-2"><strong>Tingkat Trofik IV (Konsumen Puncak / Apex):</strong> Predator teratas seperti ikan haruan besar dan buaya muara.</li>
            <li><strong>Dekomposer (Pengurai):</strong> Bakteri anaerob dan jamur menguraikan bangkai serta sisa organik menjadi unsur hara yang menyuburkan kembali tanah rawa.</li>
        </ol>
    </div>
</div>
''',
                        'did_you_know': 'Hanya sekitar 10% dari energi yang dapat diteruskan dari satu tingkat trofik ke tingkat trofik berikutnya. Sisanya hilang sebagai panas metabolisme tubuh!',
                        'summary': '• Rantai makanan mengalirkan energi dari produsen ke konsumen puncak.\n• Produsen: Teratai, Purun, Fitoplankton.\n• Konsumen I: Keong, Serangga Air.\n• Konsumen II & Puncak: Burung Bangau, Ikan Haruan, Buaya Muara.\n• Dekomposer mengembalikan nutrisi organik ke siklus alam.',
                        'knowledge_question': 'Organisme manakah yang bertugas menguraikan sisa bangkai dan daun lapuk menjadi unsur hara penyubur tanah rawa?',
                        'knowledge_options': [
                            {'text': 'Konsumen Puncak (Apex Predator)', 'correct': False, 'explanation': 'Konsumen puncak adalah pemangsa daging, bukan pengurai tanah.'},
                            {'text': 'Dekomposer / Pengurai (Bakteri & Jamur Saprofit)', 'correct': True, 'explanation': 'Benar! Pengurai mendaur ulang materi organik mati kembali menjadi nutrisi mineral tanah.'},
                            {'text': 'Produsen (Tumbuhan Hidrofit)', 'correct': False, 'explanation': 'Produsen membuat makanannya sendiri lewat fotosintesis.'},
                            {'text': 'Herbivora', 'correct': False, 'explanation': 'Herbivora memakan tumbuhan hidup.'}
                        ]
                    }
                ]
            },
            {
                'title': 'Pelestarian Ekosistem Lahan Basah',
                'slug': 'pelestarian-ekosistem-lahan-basah',
                'order': 4,
                'icon': 'shield-check',
                'short_description': 'Pelajari ancaman nyata terhadap lahan basah: sampah plastik, pencemaran air, kebakaran gambut, dan aksi konservasi nyata.',
                'color_theme': '#B26E3A',
                'learning_objectives': '1. Mengidentifikasi faktor penyebab kerusakan lahan basah di Indonesia.\n2. Menganalisis dampak kebakaran gambut dan sampah plastik perairan.\n3. Memahami konsep konservasi 3R (Rewetting, Revegetation, Revitalization).\n4. Menerapkan aksi nyata menjaga kebersihan lingkungan lahan basah.',
                'lessons': [
                    {
                        'title': 'Ancaman Nyata terhadap Kelestarian Lahan Basah',
                        'slug': 'ancaman-lahan-basah',
                        'order': 1,
                        'estimated_minutes': 8,
                        'xp_reward': 40,
                        'introduction': 'Meskipun peranannya sangat vital bagi kehidupan, lahan basah di Indonesia saat ini menghadapi tekanan eksploitasi dan ancaman kepunahan yang mengkhawatirkan.',
                        'content_html': '''
<div class="lesson-article">
    <h4>4 Ancaman Utama Lahan Basah:</h4>
    
    <div class="row g-3 my-2">
        <div class="col-md-6">
            <div class="p-3 border rounded-3 bg-light border-danger">
                <h6 class="fw-bold text-danger">1. Kebakaran & Pengeringan Lahan Gambut</h6>
                <p class="small text-muted mb-0">Pembuatan kanal buatan tanpa sekat mengeringkan kubah gambut. Saat musim kemarau, gambut kering sangat mudah terbakar dan memicu bencana kabut asap lintas batas negara yang merusak pernapasan jutaan orang.</p>
            </div>
        </div>
        <div class="col-md-6">
            <div class="p-3 border rounded-3 bg-light border-warning">
                <h6 class="fw-bold text-warning">2. Pencemaran Sampah Plastik & Limbah</h6>
                <p class="small text-muted mb-0">Kebiasaan membuang kantong plastik dan botol bekas ke sungai menyebabkan mikroplastik termakan oleh ikan rawa yang kemudian dikonsumsi oleh manusia.</p>
            </div>
        </div>
        <div class="col-md-6">
            <div class="p-3 border rounded-3 bg-light border-primary">
                <h6 class="fw-bold text-primary">3. Alih Fungsi Hutan Mangrove</h6>
                <p class="small text-muted mb-0">Penebangan pohon bakau untuk tambak udang intensif dan pemukiman pesisir memicu abrasi pantai hebat dan merusak tempat asuhan alami benih ikan laut.</p>
            </div>
        </div>
        <div class="col-md-6">
            <div class="p-3 border rounded-3 bg-light border-dark">
                <h6 class="fw-bold text-dark">4. Penangkapan Ikan Ilegal (Destructive Fishing)</h6>
                <p class="small text-muted mb-0">Penggunaan setrum listrik dan racun tuba di rawa mematikan burayak ikan kecil, menghancurkan rantai makanan air tawar dalam sekejap.</p>
            </div>
        </div>
    </div>
</div>
''',
                        'did_you_know': 'Plastik sekali pakai di perairan rawa membutuhkan waktu hingga 450 tahun untuk terurai menjadi partikel kecil, namun partikel mikroplastiknya tidak pernah benar-benar lenyap!',
                        'summary': '• Kerusakan lahan basah dipicu kanalisasi gambut, alih fungsi mangrove, sampah plastik, dan racun/setrum ikan.\n• Kebakaran gambut melepaskan jutaan ton karbon dan memicu kabut asap berbahaya.\n• Mikroplastik dari sampah perairan meracuni rantai makanan hingga manusia.',
                        'knowledge_question': 'Apa dampak buruk dari pembuatan saluran kanal buatan tanpa pintu sekat di lahan gambut alami?',
                        'knowledge_options': [
                            {'text': 'Menyebabkan kubah gambut mengering dan sangat rentan memicu kebakaran hutan hebat.', 'correct': True, 'explanation': 'Tepat sekali! Air gambut tersedot keluar sehingga gambut kehilangan kelembaban alaminya dan mudah terbakar.'},
                            {'text': 'Menambah populasi ikan air tawar secara berlebihan.', 'correct': False, 'explanation': 'Air gambut yang terkuras justru mematikan habitat ikan.'},
                            {'text': 'Menjadikan pohon galam tumbuh sepuluh kali lebih cepat.', 'correct': False, 'explanation': 'Pohon galam justru terancam mati kekeringan.'},
                            {'text': 'Membantu pembentukan es di kutub utara.', 'correct': False, 'explanation': 'Pelepasan karbon gambut justru mempercepat pemanasan global.'}
                        ]
                    },
                    {
                        'title': 'Aksi Konservasi Nyata Pelajar untuk Lahan Basah',
                        'slug': 'aksi-konservasi-pelajar',
                        'order': 2,
                        'estimated_minutes': 8,
                        'xp_reward': 45,
                        'introduction': 'Sebagai generasi muda pelajar SMP, kamu memiliki kekuatan nyata untuk menjadi pahlawan pelindung lahan basah!',
                        'content_html': '''
<div class="lesson-article">
    <p class="lead">Langkah-langkah sederhana yang berdampak besar bagi kelestarian lahan basah sekitar kita:</p>

    <div class="p-3 my-3 bg-white border rounded-3 shadow-sm">
        <ul class="mb-0">
            <li class="mb-2"><strong>Katakan Tidak pada Plastik Sekali Pakai:</strong> Bawa botol minum (tumbler) dan kantong belanja kain guna ulang. Jangan pernah membuang sampah ke parit, got, atau sungai.</li>
            <li class="mb-2"><strong>Dukung Produk Anyaman Lokal:</strong> Gunakan sedotan dan tas dari anyaman purun alami karya perajin lokal Kalimantan yang ramah lingkungan.</li>
            <li class="mb-2"><strong>Hemat dan Lindungi Kualitas Air Rumah:</strong> Hindari membuang minyak goreng bekas (jelantah) atau zat kimia berlebih langsung ke saluran pembuangan air.</li>
            <li class="mb-2"><strong>Ikut Aksi Tanam Pohon Mangrove & Galam:</strong> Bergabung dalam kegiatan ekstrakurikuler lingkungan atau komunitas pecinta alam sekolah.</li>
            <li><strong>Sebarkan Pengetahuan & Edukasi:</strong> Bagikan informasi penting tentang manfaat lahan basah kepada teman sekelas, guru, dan keluargamu!</li>
        </ul>
    </div>
</div>
''',
                        'did_you_know': 'Satu batang bibit mangrove yang kamu tanam hari ini dapat bertahan hidup lebih dari 100 tahun dan menjadi rumah bagi ribuan biota pesisir!',
                        'summary': '• Pelajar dapat beraksi nyata dengan mengurangi plastik, membawa tumbler, dan tidak mencemari saluran air.\n• Mendukung produk lestari lokal seperti purun dan menolak perusakan habitat alami.\n• Mengedukasi teman dan keluarga tentang urgensi perlindungan lahan basah nusantara.',
                        'knowledge_question': 'Tindakan manakah yang dapat segera dilakukan oleh pelajar SMP sehari-hari untuk melindungi ekosistem sungai dan rawa dari polusi?',
                        'knowledge_options': [
                            {'text': 'Membuang baterai bekas dan sampah plastik ke selokan saat hujan deras.', 'correct': False, 'explanation': 'Tindakan ini sangat mencemari dan meracuni ekosistem air.'},
                            {'text': 'Menggunakan tumbler botol minum guna ulang dan memilah sampah agar tidak mengalir ke sungai.', 'correct': True, 'explanation': 'Benar sekali! Mengurangi plastik sekali pakai secara langsung menyelamatkan perairan kita.'},
                            {'text': 'Menebang pohon bakau untuk dijadikan kayu bakar berkemah.', 'correct': False, 'explanation': 'Menebang bakau memperparah abrasi pesisir.'},
                            {'text': 'Memancing ikan rawa menggunakan baterai aki bertegangan tinggi.', 'correct': False, 'explanation': 'Menyetrum ikan adalah tindakan ilegal dan mematikan ekosistem.'}
                        ]
                    }
                ]
            }
        ]

        module_objs = {}
        for m_data in modules_data:
            lessons = m_data.pop('lessons')
            mod, _ = LearningModule.objects.update_or_create(
                slug=m_data['slug'],
                defaults=m_data
            )
            module_objs[mod.slug] = mod
            for l_data in lessons:
                Lesson.objects.update_or_create(
                    module=mod,
                    slug=l_data['slug'],
                    defaults=l_data
                )
        self.stdout.write(self.style.SUCCESS(f"[OK] {len(module_objs)} Modul Pembelajaran & Materi disemai."))

        # 8. SEED KNOWLEDGE QUIZZES
        quizzes_data = [
            {
                'title': 'Kuis Modul 1: Memahami Ekosistem Lahan Basah',
                'slug': 'kuis-modul-1',
                'module': module_objs['mengenal-ekosistem-lahan-basah'],
                'description': 'Uji pemahamanmu mengenai pengertian lahan basah, tanah hidrik, fungsi ginjal bumi, serta 4 tipe lahan basah Indonesia.',
                'xp_reward': 60,
                'pass_percentage': 70,
                'time_limit_minutes': 8,
                'order': 1,
                'questions': [
                    {
                        'text': 'Berdasarkan Konvensi Ramsar, manakah pernyataan yang BENAR mengenai kriteria ekosistem lahan basah?',
                        'explanation': 'Lahan basah mencakup wilayah perairan tawar, payau, maupun asin yang tergenang secara permanen atau musiman dengan kedalaman surut tertentu.',
                        'order': 1,
                        'points': 20,
                        'options': [
                            ('Daerah yang hanya tergenang air saat badai tsunami terjadi', False),
                            ('Wilayah daratan yang jenuh atau tergenang air tawar, payau, atau asin baik permanen maupun musiman', True),
                            ('Hanya kawasan gurun pasir yang memiliki mata air kecil di bawah tanah', False),
                            ('Kawasan hutan dataran tinggi berbatu yang tidak pernah tergenang air', False)
                        ]
                    },
                    {
                        'text': 'Mengapa lahan basah sering dijuluki oleh para ilmuwan sebagai "Ginjal Alami Bumi"?',
                        'explanation': 'Karena lahan basah menyerap limbah, menjebak sedimen, dan menyaring polutan berbahaya sebelum air mengalir lebih jauh.',
                        'order': 2,
                        'points': 20,
                        'options': [
                            ('Karena mampu menyaring polutan, mengendapkan sedimen, dan memurnikan kualitas air alami', True),
                            ('Karena bentuk fisiknya di peta satelit selalu menyerupai sepasang ginjal', False),
                            ('Karena lahan basah memproduksi garam dapur dalam jumlah besar', False),
                            ('Karena suhu air di lahan basah sama persis dengan suhu organ dalam tubuh', False)
                        ]
                    },
                    {
                        'text': 'Tipe rawa yang mengalami siklus tergenang saat musim hujan dan surut saat musim kemarau disebut...',
                        'explanation': 'Rawa lebak dipengaruhi oleh fluktuasi curah hujan musiman, berbeda dengan rawa monoton yang tergenang permanen.',
                        'order': 3,
                        'points': 20,
                        'options': [
                            ('Rawa monoton', False),
                            ('Rawa lebak', True),
                            ('Rawa gambut dalam', False),
                            ('Rawa air laut asin', False)
                        ]
                    },
                    {
                        'text': 'Tanah di lahan basah yang jenuh air dan mengalami kondisi defisiensi oksigen (anaerobik) disebut sebagai...',
                        'explanation': 'Tanah hidrik adalah tanah yang terbentuk dalam kondisi jenuh air dan anaerobik sehingga proses pelapukan organiknya berlangsung lambat.',
                        'order': 4,
                        'points': 20,
                        'options': [
                            ('Tanah vulkanik berpasir', False),
                            ('Tanah hidrik', True),
                            ('Tanah kapur tandus', False),
                            ('Tanah podsolik merah kuning', False)
                        ]
                    },
                    {
                        'text': 'Salah satu peranan penting lahan basah bagi mitigasi krisis iklim global adalah...',
                        'explanation': 'Lahan basah (khususnya gambut dan mangrove) menyimpan miliaran ton cadangan karbon bumi agar tidak terlepas ke atmosfer.',
                        'order': 5,
                        'points': 20,
                        'options': [
                            ('Menyerap dan mengunci cadangan karbon dunia dalam jumlah sangat besar', True),
                            ('Menghangatkan kutub utara agar es mencair cepat', False),
                            ('Menggantikan fungsi sinar matahari dalam fotosintesis', False),
                            ('Menyerap seluruh kandungan garam di samudra bumi', False)
                        ]
                    }
                ]
            },
            {
                'title': 'Kuis Modul 2: Eksplorasi Flora Lahan Basah',
                'slug': 'kuis-modul-2',
                'module': module_objs['mengenal-flora-lahan-basah'],
                'description': 'Uji pengetahuanmu seputar adaptasi tanaman hidrofit, aerenkim, purun, galam, dan pohon bakau.',
                'xp_reward': 60,
                'pass_percentage': 70,
                'time_limit_minutes': 8,
                'order': 2,
                'questions': [
                    {
                        'text': 'Jaringan khusus pada batang atau tangkai daun tumbuhan air yang berongga udara untuk menyalurkan oksigen ke akar disebut...',
                        'explanation': 'Jaringan aerenkim memiliki rongga udara besar yang membantu respirasi akar dan daya apung tumbuhan.',
                        'order': 1,
                        'points': 20,
                        'options': [
                            ('Jaringan aerenkim', True),
                            ('Jaringan floem pengangkut gula', False),
                            ('Jaringan epidermis lilin', False),
                            ('Jaringan meristem ujung akar', False)
                        ]
                    },
                    {
                        'text': 'Tanaman khas lahan gambut yang sering dipanen masyarakat Banjar untuk dijadikan anyaman tikar dan sedotan ramah lingkungan adalah...',
                        'explanation': 'Purun Danau (Lepironia articulata) adalah tanaman teki-tekian berongga lentur yang tumbuh melimpah di rawa gambut masam.',
                        'order': 2,
                        'points': 20,
                        'options': [
                            ('Bunga Melati', False),
                            ('Purun Danau (Lepironia articulata)', True),
                            ('Keladi Bunting', False),
                            ('Rumput Ilalang Kering', False)
                        ]
                    },
                    {
                        'text': 'Pohon khas rawa gambut dengan kulit batang tebal berlapis-lapis dan kayunya sangat awet dijadikan pondasi rumah panggung adalah...',
                        'explanation': 'Pohon Galam (Melaleuca cajuputi) terkenal sangat kokoh dan tidak lapuk ketika terendam di lumpur air rawa.',
                        'order': 3,
                        'points': 20,
                        'options': [
                            ('Pohon Jati', False),
                            ('Pohon Galam (Melaleuca cajuputi)', True),
                            ('Pohon Pinus Gunung', False),
                            ('Pohon Cemara Laut', False)
                        ]
                    },
                    {
                        'text': 'Akar tunjang pada pohon bakau (Rhizophora) memiliki fungsi ekologis utama untuk...',
                        'explanation': 'Akar tunjang mencengkeram lumpur laut, memecah energi ombak, dan menahan abrasi di pesisir.',
                        'order': 4,
                        'points': 20,
                        'options': [
                            ('Menyerap sari makanan dari pohon inang lain', False),
                            ('Menopang pohon dari hempasan ombak pesisir dan menjebak endapan lumpur', True),
                            ('Mengeluarkan aroma harum pemikat burung laut', False),
                            ('Menghangatkan air laut di sekitarnya', False)
                        ]
                    },
                    {
                        'text': 'Mengapa permukaan daun teratai tidak mudah basah atau membusuk meskipun terapung terus-menerus di atas air rawa?',
                        'explanation': 'Daun teratai dilapisi lapisan lilin (kutikula hidrofobik) yang membuat tetesan air menggelinding tanpa membasahi stomata.',
                        'order': 5,
                        'points': 20,
                        'options': [
                            ('Karena teratai dilapisi cat minyak tahan air', False),
                            ('Karena memiliki lapisan lilin (kutikula) hidrofobik di permukaan daunnya', True),
                            ('Karena daun teratai tidak memiliki stomata pertukaran udara', False),
                            ('Karena daun teratai bersuhu sangat panas', False)
                        ]
                    }
                ]
            },
            {
                'title': 'Kuis Modul 3: Kehidupan Fauna Lahan Basah',
                'slug': 'kuis-modul-3',
                'module': module_objs['mengenal-fauna-lahan-basah'],
                'description': 'Uji pengetahuanmu seputar primata bekantan, pesut Mahakam, ikan haruan, serta tingkatan trofik ekosistem.',
                'xp_reward': 60,
                'pass_percentage': 70,
                'time_limit_minutes': 8,
                'order': 3,
                'questions': [
                    {
                        'text': 'Bekantan (Nasalis larvatus) adalah primata berhidung panjang endemik pulau Kalimantan yang mendiami habitat...',
                        'explanation': 'Bekantan hidup di hutan mangrove dan hutan riparian tepi sungai yang kaya dedaunan muda dan buah pidada.',
                        'order': 1,
                        'points': 20,
                        'options': [
                            ('Gurun pasir berbatu kering', False),
                            ('Hutan mangrove pesisir dan tepian sungai (riparian)', True),
                            ('Hutan salju pegunungan tinggi', False),
                            ('Padang rumput savana terbuka', False)
                        ]
                    },
                    {
                        'text': 'Bagaimana cara Pesut Mahakam mendeteksi mangsa ikan kecil di perairan sungai yang keruh?',
                        'explanation': 'Pesut Mahakam memancarkan gelombang suara sonar berfrekuensi tinggi (ekolokasi) untuk mendeteksi mangsa dan halangan di air keruh.',
                        'order': 2,
                        'points': 20,
                        'options': [
                            ('Mengandalkan sistem ekolokasi gelombang suara sonar berfrekuensi tinggi', True),
                            ('Menggunakan penglihatan sinar-X di dalam air', False),
                            ('Menyalakan cahaya terang dari sirip punggungnya', False),
                            ('Mengejar bayangan cahaya matahari di dasar sungai', False)
                        ]
                    },
                    {
                        'text': 'Organ pernapasan tambahan pada ikan haruan (gabus) yang memungkinkannya menghirup udara bebas disebut...',
                        'explanation': 'Organ labirin adalah lipatan-lipatan tipis membran berkapiler darah di rongga insang atas untuk mengambil oksigen atmosfer.',
                        'order': 3,
                        'points': 20,
                        'options': [
                            ('Organ labirin', True),
                            ('Kantung empedu ganda', False),
                            ('Kelenjar garam bawah lidah', False),
                            ('Paru-paru buku laba-laba', False)
                        ]
                    },
                    {
                        'text': 'Dalam rantai makanan perairan rawa, posisi ikan haruan yang memangsa katak dan ikan kecil berada pada tingkat...',
                        'explanation': 'Ikan haruan bertindak sebagai predator sekunder hingga konsumen puncak di rawa-rawa dangkal.',
                        'order': 4,
                        'points': 20,
                        'options': [
                            ('Produsen utama', False),
                            ('Konsumen sekunder / Konsumen puncak', True),
                            ('Herbivora pemakan rumput', False),
                            ('Pengurai / Dekomposer', False)
                        ]
                    },
                    {
                        'text': 'Apa peran utama burung bangau kuntul kecil di ekosistem perairan rawa?',
                        'explanation': 'Burung bangau memangsa serangga air dan ikan sakit, sehingga mengontrol hama dan menjaga kesehatan ekosistem perairan.',
                        'order': 5,
                        'points': 20,
                        'options': [
                            ('Mengendalikan populasi serangga air, katak, dan ikan kecil sebagai konsumen', True),
                            ('Membuat sarang di bawah lumpur air untuk menghasilkan madu', False),
                            ('Menghasilkan biji tumbuhan teratai secara langsung', False),
                            ('Memurnikan kandungan garam di air laut', False)
                        ]
                    }
                ]
            },
            {
                'title': 'Kuis Modul 4: Konservasi & Penyelamatan Lahan Basah',
                'slug': 'kuis-modul-4',
                'module': module_objs['pelestarian-ekosistem-lahan-basah'],
                'description': 'Uji pemahamanmu tentang pencegahan kebakaran gambut, bahaya plastik perairan, dan aksi nyata menjaga bumi.',
                'xp_reward': 60,
                'pass_percentage': 70,
                'time_limit_minutes': 8,
                'order': 4,
                'questions': [
                    {
                        'text': 'Mengapa kebakaran pada lahan gambut yang kering sangat sulit dipadamkan dibandingkan kebakaran hutan tanah biasa?',
                        'explanation': 'Api gambut merambat di lapisan bawah tanah tanpa nyala api terbuka (smoldering) sehingga terus membara berbulan-bulan.',
                        'order': 1,
                        'points': 20,
                        'options': [
                            ('Karena api di lahan gambut terbakar di lapisan bawah tanah berserat tebal (smoldering)', True),
                            ('Karena tanah gambut mengandung bensin cair murni', False),
                            ('Karena air tidak dapat menyentuh permukaan gambut sama sekali', False),
                            ('Karena di lahan gambut tidak ada udara yang berhembus', False)
                        ]
                    },
                    {
                        'text': 'Prinsip 3R dalam restorasi lahan gambut yang terdegradasi meliputi...',
                        'explanation': '3R Restorasi Gambut: Rewetting (pembasahan kembali dengan sekat kanal), Revegetation (penanaman tanaman asli), Revitalization (pemberdayaan ekonomi masyarakat).',
                        'order': 2,
                        'points': 20,
                        'options': [
                            ('Rewetting, Revegetation, dan Revitalization', True),
                            ('Reduce, Reuse, dan Recycle', False),
                            ('Reboisasi, Relokasi, dan Reklamasi', False),
                            ('Running, Reading, dan Recycling', False)
                        ]
                    },
                    {
                        'text': 'Bahaya utama dari sampah plastik yang dibuang ke ekosistem perairan sungai dan rawa adalah...',
                        'explanation': 'Plastik terfragmentasi menjadi mikroplastik yang tertelan biota air dan menumpuk racun berbahaya dalam rantai makanan hingga ke piring manusia.',
                        'order': 3,
                        'points': 20,
                        'options': [
                            ('Hancur menjadi mikroplastik yang tertelan ikan dan meracuni rantai makanan manusia', True),
                            ('Membuat air sungai menjadi berwarna merah muda cerah', False),
                            ('Meningkatkan kandungan oksigen di dalam air secara drastis', False),
                            ('Membuat tumbuhan eceng gondok menghasilkan buah emas', False)
                        ]
                    },
                    {
                        'text': 'Metode penangkapan ikan manakah yang sangat dilarang keras karena merusak seluruh tatanan ekosistem perairan rawa?',
                        'explanation': 'Penggunaan racun kimia (potas/tuba) dan aliran listrik (setrum) mematikan seluruh benih dan organisme non-target.',
                        'order': 4,
                        'points': 20,
                        'options': [
                            ('Menggunakan pancing kail tunggal secara sabar', False),
                            ('Menggunakan aliran listrik tegangan tinggi (setrum) dan racun kimia', True),
                            ('Menggunakan bubu tradisional bambu berlubang ramah anak ikan', False),
                            ('Menunggu ikan meloncat di tepian rawa', False)
                        ]
                    },
                    {
                        'text': 'Aksi nyata paling mudah dan konsisten yang dapat dilakukan siswa SMP setiap hari di sekolah untuk menjaga lingkungan adalah...',
                        'explanation': 'Membawa botol minum tumbler dan memilah sampah mengurangi beban timbulan plastik ke perairan sungai.',
                        'order': 5,
                        'points': 20,
                        'options': [
                            ('Membawa tumbler botol minum guna ulang dan memilah sampah di tempatnya', True),
                            ('Membeli makanan berkemasan plastik sebanyak-banyaknya', False),
                            ('Membuang bungkus es plastik ke selokan air sekolah saat hujan', False),
                            ('Menghindari minum air bersih seharian', False)
                        ]
                    }
                ]
            }
        ]

        quiz_count = 0
        for q_data in quizzes_data:
            questions = q_data.pop('questions')
            quiz, _ = Quiz.objects.update_or_create(
                slug=q_data['slug'],
                defaults=q_data
            )
            quiz_count += 1
            for qn in questions:
                q_text = qn['text']
                q_expl = qn['explanation']
                q_ord = qn['order']
                q_pts = qn['points']
                opts = qn['options']
                quest, _ = Question.objects.update_or_create(
                    quiz=quiz,
                    order=q_ord,
                    defaults={
                        'text': q_text,
                        'explanation': q_expl,
                        'points': q_pts
                    }
                )
                AnswerOption.objects.filter(question=quest).delete()
                for opt_idx, (opt_text, opt_correct) in enumerate(opts, start=1):
                    AnswerOption.objects.create(
                        question=quest,
                        text=opt_text,
                        is_correct=opt_correct,
                        order=opt_idx
                    )
        self.stdout.write(self.style.SUCCESS(f"[OK] {quiz_count} Kuis Pengetahuan & Butir Soal disemai."))

        # 9. SEED MINI GAMES
        games_data = [
            {
                'title': 'Tebak Flora & Fauna Lahan Basah',
                'slug': 'tebak-spesies',
                'description': 'Uji ketajaman matamu dalam mengidentifikasi spesies satwa dan tumbuhan khas lahan basah nusantara berdasarkan ciri fisik dan fotonya.',
                'instructions': 'Perhatikan visual dan petunjuk ciri organisme yang muncul, lalu pilih satu jawaban yang paling tepat dari 4 opsi yang tersedia sebelum batas waktu habis!',
                'xp_reward': 40,
                'icon_name': 'eye',
                'order': 1
            },
            {
                'title': 'Pasangkan Habitat Lahan Basah',
                'slug': 'pasangkan-habitat',
                'description': 'Cocokkan setiap organisme dengan ekosistem habitat aslinya yang paling tepat (Gambut, Mangrove, Rawa Tawar, atau Sungai).',
                'instructions': 'Seret atau klik kartu organisme, lalu pasangkan ke wadah habitat lahan basah yang sesuai dengan karakteristik biologisnya.',
                'xp_reward': 45,
                'icon_name': 'split',
                'order': 2
            },
            {
                'title': 'Susun Rantai Makanan Seimbang',
                'slug': 'susun-rantai-makanan',
                'description': 'Rangkai tingkatan trofik rantai makanan dari Produsen, Konsumen I, Konsumen II, hingga Konsumen Puncak dan Pengurai.',
                'instructions': 'Susun kartu organisme secara berurutan sesuai arah aliran energi yang tepat dari produsen pembuat energi hingga predator teratas.',
                'xp_reward': 50,
                'icon_name': 'link',
                'order': 3
            }
        ]
        for g_data in games_data:
            Game.objects.update_or_create(
                slug=g_data['slug'],
                defaults=g_data
            )
        self.stdout.write(self.style.SUCCESS("[OK] 3 Eco Challenge Mini Games disemai."))

        # 10. SEED ECO MISSIONS
        missions_data = [
            {
                'title': 'Kurangi Jejak Plastik di Sungai Sekitarmu',
                'slug': 'kurangi-jejak-plastik',
                'category': 'waste',
                'difficulty': 'easy',
                'learning_objective': 'Melatih komitmen mengurangi konsumsi plastik sekali pakai yang berpotensi hanyut mencemari perairan lahan basah.',
                'instructions': 'Gunakan tumbler botol minum dan kantong belanja guna ulang selama 3 hari berturut-turut. Hitung berapa botol plastik yang berhasil kamu cegah dari tempat sampah!',
                'xp_reward': 50,
                'badge_reward': badge_objs['conservation-hero'],
                'icon_name': 'trash-2',
                'order': 1
            },
            {
                'title': 'Lindungi Kualitas Saluran Air Rumah Tangga',
                'slug': 'lindungi-kualitas-air',
                'category': 'water',
                'difficulty': 'medium',
                'learning_objective': 'Memahami dampak limbah rumah tangga cair terhadap keasaman dan kebersihan air ekosistem rawa.',
                'instructions': 'Periksa saluran air limbah di rumahmu. Pastikan tidak ada minyak jelantah sisa penggorengan yang dibuang langsung ke wastafel atau parit got. Kumpulkan minyak jelantah ke dalam wadah jeriken daur ulang.',
                'xp_reward': 75,
                'badge_reward': badge_objs['conservation-hero'],
                'icon_name': 'droplets',
                'order': 2
            },
            {
                'title': 'Detektif Biodiversitas Tumbuhan Air Sekitar',
                'slug': 'detektif-tumbuhan-air',
                'category': 'biodiversity',
                'difficulty': 'medium',
                'learning_objective': 'Mengasah kepekaan observasi lapangan terhadap tanaman hidrofit dan gulma air lokal.',
                'instructions': 'Amati selokan, parit, kolam, atau sungai terdekat di lingkungan sekitarmu. Temukan minimal 2 jenis tumbuhan air (misalnya eceng gondok, kiambang, atau kangkung air) dan catat bentuk adaptasi daunnya.',
                'xp_reward': 80,
                'badge_reward': badge_objs['flora-detective'],
                'icon_name': 'search',
                'order': 3
            },
            {
                'title': 'Duta Kampanye Penyelamat Gambut & Mangrove',
                'slug': 'duta-kampanye-lahan-basah',
                'category': 'advocacy',
                'difficulty': 'challenge',
                'learning_objective': 'Mengembangkan kepemimpinan lingkungan dan kecakapan komunikasi sains kepada sesama generasi muda.',
                'instructions': 'Bagikan 1 fakta menarik tentang peranan spons gambut atau benteng mangrove kepada minimal 3 orang teman sekelas atau anggota keluargamu, lalu catat tanggapan mereka.',
                'xp_reward': 100,
                'badge_reward': badge_objs['conservation-hero'],
                'icon_name': 'megaphone',
                'order': 4
            }
        ]
        for m_data in missions_data:
            EcoMission.objects.update_or_create(
                slug=m_data['slug'],
                defaults=m_data
            )
        self.stdout.write(self.style.SUCCESS("[OK] 4 Eco Missions Lingkungan disemai."))

        self.stdout.write(self.style.SUCCESS('\n=== SEMUA DATA AWAL GREEN WETLAND BERHASIL DISEMAI SECARA LENGKAP! ==='))
