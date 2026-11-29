from django.test import TestCase, Client
from django.urls import reverse
from .models import Habitat, OrganismCategory, Organism

class ExplorerTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.hab_gambut = Habitat.objects.create(name='Lahan Gambut', slug='lahan-gambut', description='Gambut', characteristics='Asam')
        self.hab_mangrove = Habitat.objects.create(name='Hutan Mangrove', slug='hutan-mangrove', description='Mangrove', characteristics='Payau')
        self.cat_fauna = OrganismCategory.objects.create(name='Fauna', slug='fauna')
        self.cat_flora = OrganismCategory.objects.create(name='Flora', slug='flora')

        self.bekantan = Organism.objects.create(
            name='Bekantan',
            scientific_name='Nasalis larvatus',
            slug='bekantan',
            category=self.cat_fauna,
            habitat=self.hab_mangrove,
            trophic_level='consumer_1',
            physical_characteristics='Monyet hidung panjang',
            ecological_role='Herbivora mangrove',
            interesting_facts='Perenang ulung'
        )
        self.purun = Organism.objects.create(
            name='Purun Danau',
            scientific_name='Lepironia articulata',
            slug='purun-danau',
            category=self.cat_flora,
            habitat=self.hab_gambut,
            trophic_level='producer',
            physical_characteristics='Teki silindris',
            ecological_role='Fitoremediasi',
            interesting_facts='Bahan anyaman'
        )

    def test_explorer_index_and_filters(self):
        resp = self.client.get(reverse('explorer:index'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Bekantan')
        self.assertContains(resp, 'Purun Danau')

        # Filter by category flora
        resp_flora = self.client.get(reverse('explorer:index') + '?category=flora')
        self.assertContains(resp_flora, 'Purun Danau')
        self.assertNotContains(resp_flora, 'Nasalis larvatus')

        # Filter by habitat gambut
        resp_gambut = self.client.get(reverse('explorer:index') + '?habitat=lahan-gambut')
        self.assertContains(resp_gambut, 'Purun Danau')
        self.assertNotContains(resp_gambut, 'Bekantan')

    def test_organism_detail_view(self):
        resp = self.client.get(self.bekantan.get_absolute_url())
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Nasalis larvatus')
        self.assertContains(resp, 'Monyet hidung panjang')
