from django.db import models
from apps.explorer.models import Habitat, Organism

class FoodChain(models.Model):
    title = models.CharField('Judul Rantai Makanan', max_length=150)
    slug = models.SlugField('Slug', unique=True, max_length=100)
    habitat = models.ForeignKey(Habitat, on_delete=models.CASCADE, related_name='food_chains')
    description = models.TextField('Deskripsi Aliran Energi')
    order = models.PositiveSmallIntegerField('Urutan', default=1)

    class Meta:
        verbose_name = 'Rantai Makanan'
        verbose_name_plural = 'Rantai Makanan'
        ordering = ['order', 'title']

    def __str__(self):
        return f"{self.title} ({self.habitat.name})"


class FoodChainOrganism(models.Model):
    food_chain = models.ForeignKey(FoodChain, on_delete=models.CASCADE, related_name='steps')
    organism = models.ForeignKey(Organism, on_delete=models.CASCADE, related_name='food_chain_steps')
    step_order = models.PositiveSmallIntegerField('Urutan Tingkat Trofik (1=Produsen, 2=Konsumen I, ...)')
    trophic_label = models.CharField('Label Trofik', max_length=50) # Produsen, Konsumen I, Konsumen II, Apex, Dekomposer
    energy_transfer_note = models.TextField('Catatan Transfer Energi & Nutrisi', blank=True)

    class Meta:
        verbose_name = 'Langkah Trofik Rantai Makanan'
        verbose_name_plural = 'Langkah Trofik Rantai Makanan'
        ordering = ['step_order']
        constraints = [
            models.UniqueConstraint(fields=['food_chain', 'step_order'], name='unique_chain_step')
        ]

    def __str__(self):
        return f"{self.food_chain.title} - Step {self.step_order}: {self.organism.name} ({self.trophic_label})"


class EcosystemScenario(models.Model):
    SCENARIO_TYPES = [
        ('pollution', 'Pencemaran Limbah Air Meningkat'),
        ('vegetation_loss', 'Penurunan Luas Vegetasi (Purun & Galam)'),
        ('predator_loss', 'Kepunahan Predator Puncak (Buaya & Gabus)'),
        ('peat_drainage', 'Pengeringan & Kebakaran Lahan Gambut'),
    ]

    title = models.CharField('Judul Skenario Simulasi', max_length=150)
    slug = models.SlugField('Slug Skenario', unique=True, max_length=100)
    scenario_type = models.CharField('Tipe Masalah Lingkungan', max_length=30, choices=SCENARIO_TYPES)
    description = models.TextField('Latar Belakang Kasus Lingkungan')
    question_prompt = models.CharField('Pertanyaan Eksplorasi Siswa', max_length=255)
    
    # Detailed dynamic simulation data (JSON format)
    # Includes levels: Normal (0%), Ringan (25%), Sedang (50%), Parah (75%), Bencana (100%)
    simulation_matrix = models.JSONField(
        'Matriks Dampak Ekologis (JSON)',
        default=dict,
        help_text='Menyimpan parameter perubahan biomassa produsen, konsumen, mutu air, dan dampak rantai makanan.'
    )
    educational_conclusion = models.TextField('Kesimpulan Ilmiah & Solusi Konservasi')

    class Meta:
        verbose_name = 'Skenario Simulasi Ekosistem'
        verbose_name_plural = 'Skenario Simulasi Ekosistem'

    def __str__(self):
        return self.title
