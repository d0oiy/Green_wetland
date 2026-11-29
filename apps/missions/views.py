from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import EcoMission, MissionCompletion
from apps.gamification.services import award_xp, evaluate_student_badges

def mission_list_view(request):
    missions = EcoMission.objects.select_related('badge_reward').all()
    completed_mission_ids = set()

    if request.user.is_authenticated:
        completed_mission_ids = set(
            MissionCompletion.objects.filter(user=request.user).values_list('mission_id', flat=True)
        )

    mission_cards = []
    for m in missions:
        mission_cards.append({
            'mission': m,
            'is_completed': m.id in completed_mission_ids,
        })

    completed_count = len(completed_mission_ids)
    total_count = missions.count()

    context = {
        'mission_cards': mission_cards,
        'completed_count': completed_count,
        'total_count': total_count,
    }
    return render(request, 'missions/mission_list.html', context)


def mission_detail_view(request, slug):
    mission = get_object_or_404(EcoMission.objects.select_related('badge_reward'), slug=slug)
    completion = None
    if request.user.is_authenticated:
        completion = MissionCompletion.objects.filter(user=request.user, mission=mission).first()

    context = {
        'mission': mission,
        'completion': completion,
    }
    return render(request, 'missions/mission_detail.html', context)


@login_required
def submit_mission_action(request, slug):
    mission = get_object_or_404(EcoMission, slug=slug)
    user = request.user

    if request.method != 'POST':
        return redirect('missions:detail', slug=slug)

    # Check if already completed
    if MissionCompletion.objects.filter(user=user, mission=mission).exists():
        messages.info(request, f"Misi '{mission.title}' sudah pernah kamu selesaikan sebelumnya.")
        return redirect('missions:detail', slug=slug)

    action_taken = request.POST.get('action_taken', '').strip()
    student_reflection = request.POST.get('student_reflection', '').strip()

    if len(action_taken) < 10 or len(student_reflection) < 10:
        messages.error(request, "Mohon ceritakan tindakan nyata dan refleksimu secara lengkap (minimal 10 karakter).")
        return redirect('missions:detail', slug=slug)

    completion = MissionCompletion.objects.create(
        user=user,
        mission=mission,
        action_taken=action_taken,
        student_reflection=student_reflection,
        xp_awarded=mission.xp_reward,
        completed_at=timezone.now()
    )

    reward_result = award_xp(
        user=user,
        amount=mission.xp_reward,
        reason=f"Menyelesaikan Eco Mission: {mission.title}",
        source_type='mission',
        source_id=str(mission.id)
    )

    evaluate_student_badges(user)

    msg = f"Luar biasa! Kamu telah menyelesaikan misi '{mission.title}' dan berkontribusi nyata menjaga bumi. Kamu memperoleh +{mission.xp_reward} XP!"
    if reward_result['level_up']:
        msg += f" Selamat atas kenaikan ke Level {reward_result['new_level']}!"
    messages.success(request, msg)

    return redirect('missions:detail', slug=slug)
