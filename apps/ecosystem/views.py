import json
from django.shortcuts import render, get_object_or_404
from .models import FoodChain, FoodChainOrganism, EcosystemScenario
from apps.explorer.models import Organism, Habitat

def lab_index_view(request):
    food_chains = FoodChain.objects.select_related('habitat').prefetch_related('steps__organism').all()
    scenarios = EcosystemScenario.objects.all()
    habitats = Habitat.objects.all()

    context = {
        'food_chains': food_chains,
        'scenarios': scenarios,
        'habitats': habitats,
    }
    return render(request, 'ecosystem/lab_index.html', context)


def food_chain_view(request, slug=None):
    chains = FoodChain.objects.select_related('habitat').prefetch_related('steps__organism__category').all()
    if slug:
        active_chain = get_object_or_404(chains, slug=slug)
    else:
        active_chain = chains.first()

    steps = active_chain.steps.select_related('organism').order_by('step_order') if active_chain else []

    context = {
        'chains': chains,
        'active_chain': active_chain,
        'steps': steps,
    }
    return render(request, 'ecosystem/food_chain.html', context)


def food_web_view(request):
    # Retrieve all key organisms across trophic tiers for the interactive web
    producers = Organism.objects.filter(trophic_level='producer').select_related('habitat')
    primary_consumers = Organism.objects.filter(trophic_level='consumer_1').select_related('habitat')
    secondary_consumers = Organism.objects.filter(trophic_level='consumer_2').select_related('habitat')
    apex_predators = Organism.objects.filter(trophic_level='consumer_3').select_related('habitat')

    # Construct food web relationship links
    web_links = [
        {'source': 'purun-danau', 'target': 'burung-bangau-kuntul', 'type': 'shelter', 'label': 'Tempat Berlindung'},
        {'source': 'teratai-merah', 'target': 'burung-bangau-kuntul', 'type': 'energy', 'label': 'Serangga Air di Bunga Teratai dimakan Bangau'},
        {'source': 'eceng-gondok', 'target': 'ikan-haruan-gabus', 'type': 'shelter', 'label': 'Akar Eceng Gondok Tempat Bertelur Benih Ikan'},
        {'source': 'pohon-bakau', 'target': 'bekantan', 'type': 'food', 'label': 'Daun Muda & Buah Bakau dimakan Bekantan'},
        {'source': 'pohon-galam', 'target': 'purun-danau', 'type': 'microclimate', 'label': 'Kanopi Galam Menjaga Kelembaban Gambut'},
        {'source': 'bekantan', 'target': 'buaya-muara', 'type': 'predation', 'label': 'Bekantan Rentan Disergap Buaya Saat Berenang'},
        {'source': 'burung-bangau-kuntul', 'target': 'ikan-haruan-gabus', 'type': 'competition', 'label': 'Bersaing Memburu Ikan Kecil di Rawa'},
        {'source': 'ikan-haruan-gabus', 'target': 'buaya-muara', 'type': 'predation', 'label': 'Ikan Haruan Dewasa dapat dimangsa Buaya'},
        {'source': 'ekosistem-sungai', 'target': 'pesut-mahakam', 'type': 'habitat', 'label': 'Sungai Menyediakan Ikan Mangsa bagi Pesut'},
    ]

    context = {
        'producers': producers,
        'primary_consumers': primary_consumers,
        'secondary_consumers': secondary_consumers,
        'apex_predators': apex_predators,
        'web_links': web_links,
    }
    return render(request, 'ecosystem/food_web.html', context)


def simulation_view(request, slug=None):
    scenarios = EcosystemScenario.objects.all()
    if slug:
        active_scenario = get_object_or_404(scenarios, slug=slug)
    else:
        active_scenario = scenarios.first()

    matrix_json = json.dumps(active_scenario.simulation_matrix) if active_scenario else '{}'

    context = {
        'scenarios': scenarios,
        'active_scenario': active_scenario,
        'matrix_json': matrix_json,
    }
    return render(request, 'ecosystem/simulation.html', context)
