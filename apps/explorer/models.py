from django.db import models
from django.urls import reverse

class Habitat(models.Model):
    name = models.CharField('Nama Habitat', max_length=150)
    slug = models.SlugField('Slug Habitat', unique=True, max_length=100)
    description = models.TextField('Deskripsi Habitat')
    characteristics = models.TextField('Karakteristik Lingkungan & Air')
    threat_level = models.CharField('Tingkat Kerentanan', max_length=50, default='Tinggi')
    icon_name = models.CharField('Icon Lucide', max_length=50, default='trees')
    color_code = models.CharField('Warna Indikator', max_length=20, default='#5D866C')
    image_url = models.CharField('URL Gambar Habitat', max_length=255, blank=True)

    class Meta:
        verbose_name = 'Habitat Lahan Basah'
        verbose_name_plural = 'Habitat Lahan Basah'
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('explorer:habitat_detail', kwargs={'slug': self.slug})


class OrganismCategory(models.Model):
    name = models.CharField('Kategori', max_length=50) # 'Flora' or 'Fauna'
    slug = models.SlugField('Slug Kategori', unique=True, max_length=50)
    description = models.TextField('Deskripsi Kategori', blank=True)

    class Meta:
        verbose_name = 'Kategori Organisme'
        verbose_name_plural = 'Kategori Organisme'

    def __str__(self):
        return self.name


class Organism(models.Model):
    CONSERVATION_CHOICES = [
        ('CR', 'Kritis (Critically Endangered)'),
        ('EN', 'Terancam Punah (Endangered)'),
        ('VU', 'Rentan (Vulnerable)'),
        ('NT', 'Hampir Terancam (Near Threatened)'),
        ('LC', 'Risiko Rendah (Least Concern)'),
    ]

    TROPHIC_CHOICES = [
        ('producer', 'Produsen (Autotrof)'),
        ('consumer_1', 'Konsumen I (Herbivora)'),
        ('consumer_2', 'Konsumen II (Karnivora/Insektivora)'),
        ('consumer_3', 'Konsumen Puncak (Apex Predator)'),
        ('decomposer', 'Dekomposer / Pengurai (Saprotrof)'),
    ]

    name = models.CharField('Nama Umum (Indonesia)', max_length=150)
    local_name = models.CharField('Nama Lokal / Daerah (Banjar/Dayak)', max_length=150, blank=True)
    scientific_name = models.CharField('Nama Ilmiah (Binomial)', max_length=150)
    slug = models.SlugField('Slug', unique=True, max_length=120)
    
    category = models.ForeignKey(OrganismCategory, on_delete=models.CASCADE, related_name='organisms')
    habitat = models.ForeignKey(Habitat, on_delete=models.CASCADE, related_name='organisms')
    trophic_level = models.CharField('Tingkat Trofik', max_length=30, choices=TROPHIC_CHOICES, default='producer')
    
    physical_characteristics = models.TextField('Karakteristik Fisik & Morfologi')
    ecological_role = models.TextField('Peranan Ekologis dalam Ekosistem')
    interesting_facts = models.TextField('Fakta Unik & Menarik')
    conservation_status = models.CharField('Status Konservasi IUCN', max_length=10, choices=CONSERVATION_CHOICES, default='LC')
    conservation_note = models.TextField('Catatan Ancaman & Konservasi', blank=True)
    
    image_url = models.CharField('URL Gambar Organisme', max_length=255, blank=True)
    svg_icon = models.CharField('Identitas Visual / SVG Tag', max_length=50, blank=True)
    is_featured = models.BooleanField('Tampilkan di Beranda (Featured)', default=False)

    class Meta:
        verbose_name = 'Organisme Lahan Basah'
        verbose_name_plural = 'Organisme Lahan Basah'
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.scientific_name})"

    def get_absolute_url(self):
        return reverse('explorer:organism_detail', kwargs={'slug': self.slug})

    @property
    def conservation_display(self):
        return dict(self.CONSERVATION_CHOICES).get(self.conservation_status, 'Tidak Diketahui')

    @property
    def trophic_display(self):
        return dict(self.TROPHIC_CHOICES).get(self.trophic_level, self.trophic_level)
