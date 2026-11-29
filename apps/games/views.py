import json
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Game, GameAttempt
from apps.explorer.models import Organism, Habitat
from apps.ecosystem.models import FoodChain
from apps.gamification.services import award_xp, evaluate_student_badges

def games_index_view(request):
    games = Game.objects.all()
    user_attempts_map = {}

    if request.user.is_authenticated:
        for g in games:
            best_att = request.user.game_attempts.filter(game=g).order_by('-score').first()
            user_attempts_map[g.id] = best_att

    game_cards = []
    for g in games:
        game_cards.append({
            'game': g,
            'best_attempt': user_attempts_map.get(g.id),
        })

    context = {
        'game_cards': game_cards,
    }
    return render(request, 'games/games_index.html', context)


def game_play_view(request, slug):
    game = get_object_or_404(Game, slug=slug)

    # Dynamic data payload based on game type
    game_payload = {}

    if game.slug == 'tebak-spesies':
        # Select 5 distinct organisms for the guessing game
        selected_orgs = Organism.objects.select_related('category', 'habitat').order_by('?')[:5]
        rounds = []
        all_names = list(Organism.objects.values_list('name', flat=True))

        for org in selected_orgs:
            # Generate 3 distractors
            distractors = [n for n in all_names if n != org.name][:3]
            options = distractors + [org.name]
            import random
            random.shuffle(options)

            rounds.append({
                'id': org.id,
                'correct_name': org.name,
                'scientific_name': org.scientific_name,
                'clue': org.physical_characteristics[:180] + '...',
                'ecological_role': org.ecological_role[:140] + '...',
                'habitat_name': org.habitat.name,
                'category': org.category.name,
                'svg_icon': org.svg_icon or 'leaf',
                'options': options,
            })
        game_payload['rounds'] = rounds

    elif game.slug == 'pasangkan-habitat':
        # Provide organisms and target habitats
        orgs = Organism.objects.select_related('habitat').order_by('?')[:6]
        items = []
        for o in orgs:
            items.append({
                'id': o.id,
                'name': o.name,
                'category': o.category.name,
                'correct_habitat_slug': o.habitat.slug,
                'correct_habitat_name': o.habitat.name,
                'svg_icon': o.svg_icon or 'plant',
            })
        habitats = list(Habitat.objects.values('id', 'slug', 'name', 'color_code', 'icon_name'))
        game_payload['items'] = items
        game_payload['habitats'] = habitats

    elif game.slug == 'susun-rantai-makanan':
        # Provide food chain steps in scrambled order
        chain = FoodChain.objects.prefetch_related('steps__organism').first()
        steps_data = []
        if chain:
            for st in chain.steps.order_by('step_order'):
                steps_data.append({
                    'step_order': st.step_order,
                    'name': st.organism.name,
                    'scientific_name': st.organism.scientific_name,
                    'trophic_label': st.trophic_label,
                    'svg_icon': st.organism.svg_icon or 'link',
                })
        game_payload['chain_title'] = chain.title if chain else 'Rantai Makanan Rawa'
        game_payload['steps'] = steps_data

    best_attempt = None
    if request.user.is_authenticated:
        best_attempt = request.user.game_attempts.filter(game=game).order_by('-score').first()

    context = {
        'game': game,
        'game_payload_json': json.dumps(game_payload),
        'best_attempt': best_attempt,
    }
    return render(request, f"games/{game.slug.replace('-', '_')}.html", context)


@login_required
@require_POST
def submit_game_score_api(request, slug):
    game = get_object_or_404(Game, slug=slug)
    user = request.user

    try:
        data = json.loads(request.body.decode('utf-8'))
        score = int(data.get('score', 0))
        max_score = int(data.get('max_score', 100))
    except (ValueError, json.JSONDecodeError):
        return JsonResponse({'success': False, 'error': 'Format payload tidak valid.'}, status=400)

    score = max(0, min(score, max_score))

    # Calculate proportional XP based on score ratio
    ratio = score / max_score if max_score > 0 else 0
    calculated_xp = int(game.xp_reward * ratio)

    # Record attempt
    attempt = GameAttempt.objects.create(
        user=user,
        game=game,
        score=score,
        max_score=max_score,
        xp_awarded=calculated_xp
    )

    # Award XP (duplicate protection allows first pass or unique game attempt id)
    # Using unique key per game first completion to prevent repetitive XP farming
    xp_key = f"game_{game.slug}"
    reward_result = award_xp(
        user=user,
        amount=calculated_xp,
        reason=f"Menyelesaikan Game: {game.title} (Skor: {score}/{max_score})",
        source_type='game',
        source_id=xp_key
    )

    evaluate_student_badges(user)

    return JsonResponse({
        'success': True,
        'score': score,
        'max_score': max_score,
        'xp_awarded': reward_result['xp_added'],
        'already_had_xp': reward_result['already_awarded'],
        'new_total_xp': reward_result['new_total'],
        'level_up': reward_result['level_up'],
        'new_level': reward_result['new_level'],
        'badges_unlocked': reward_result['badges_unlocked'],
    })
