from django.shortcuts import render
from django.db.models import Q
from apps.explorer.models import Organism, Habitat
from apps.learning.models import LearningModule, Lesson
from apps.ecosystem.models import FoodChain
from apps.missions.models import EcoMission
from apps.quizzes.models import Quiz

def landing_page_view(request):
    featured_organisms = Organism.objects.filter(is_featured=True).select_related('category', 'habitat')[:6]
    habitats = Habitat.objects.all()[:4]
    modules = LearningModule.objects.prefetch_related('lessons').all().order_by('order')
    food_chains = FoodChain.objects.select_related('habitat').all()[:2]
    missions = EcoMission.objects.all()[:3]

    context = {
        'featured_organisms': featured_organisms,
        'habitats': habitats,
        'modules': modules,
        'food_chains': food_chains,
        'missions': missions,
    }
    return render(request, 'core/landing.html', context)


def about_page_view(request):
    return render(request, 'core/about.html')


def global_search_view(request):
    q = request.GET.get('q', '').strip()
    organisms = []
    lessons = []
    quizzes = []
    missions = []

    if q:
        organisms = Organism.objects.filter(
            Q(name__icontains=q) |
            Q(scientific_name__icontains=q) |
            Q(local_name__icontains=q) |
            Q(physical_characteristics__icontains=q) |
            Q(ecological_role__icontains=q)
        ).select_related('category', 'habitat')[:8]

        lessons = Lesson.objects.filter(
            Q(title__icontains=q) |
            Q(introduction__icontains=q) |
            Q(summary__icontains=q)
        ).select_related('module')[:6]

        quizzes = Quiz.objects.filter(
            Q(title__icontains=q) |
            Q(description__icontains=q)
        )[:4]

        missions = EcoMission.objects.filter(
            Q(title__icontains=q) |
            Q(learning_objective__icontains=q)
        )[:4]

    total_results = len(organisms) + len(lessons) + len(quizzes) + len(missions)

    context = {
        'query': q,
        'organisms': organisms,
        'lessons': lessons,
        'quizzes': quizzes,
        'missions': missions,
        'total_results': total_results,
    }
    return render(request, 'core/search.html', context)
