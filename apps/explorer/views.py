from django.shortcuts import render, get_object_or_404
from django.db.models import Q, Count
from .models import Habitat, OrganismCategory, Organism

def explorer_index_view(request):
    q = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category', 'all')
    habitat_slug = request.GET.get('habitat', 'all')
    trophic = request.GET.get('trophic', 'all')

    organisms = Organism.objects.select_related('category', 'habitat').all()

    if q:
        organisms = organisms.filter(
            Q(name__icontains=q) |
            Q(scientific_name__icontains=q) |
            Q(local_name__icontains=q) |
            Q(physical_characteristics__icontains=q) |
            Q(ecological_role__icontains=q)
        )

    if category_slug != 'all':
        organisms = organisms.filter(category__slug=category_slug)

    if habitat_slug != 'all':
        organisms = organisms.filter(habitat__slug=habitat_slug)

    if trophic != 'all':
        organisms = organisms.filter(trophic_level=trophic)

    habitats = Habitat.objects.annotate(org_count=Count('organisms')).all()
    categories = OrganismCategory.objects.annotate(org_count=Count('organisms')).all()

    context = {
        'organisms': organisms,
        'habitats': habitats,
        'categories': categories,
        'current_q': q,
        'current_category': category_slug,
        'current_habitat': habitat_slug,
        'current_trophic': trophic,
        'total_count': organisms.count(),
    }
    return render(request, 'explorer/explorer_index.html', context)


def organism_detail_view(request, slug):
    organism = get_object_or_404(Organism.objects.select_related('category', 'habitat'), slug=slug)
    related_organisms = Organism.objects.filter(
        habitat=organism.habitat
    ).exclude(id=organism.id)[:4]

    context = {
        'organism': organism,
        'related_organisms': related_organisms,
    }
    return render(request, 'explorer/organism_detail.html', context)


def habitat_detail_view(request, slug):
    habitat = get_object_or_404(Habitat.objects.prefetch_related('organisms__category', 'food_chains'), slug=slug)
    flora = habitat.organisms.filter(category__slug='flora')
    fauna = habitat.organisms.filter(category__slug='fauna')
    food_chains = habitat.food_chains.all()

    context = {
        'habitat': habitat,
        'flora': flora,
        'fauna': fauna,
        'food_chains': food_chains,
    }
    return render(request, 'explorer/habitat_detail.html', context)
