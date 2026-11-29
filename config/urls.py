from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.core.urls', namespace='core')),
    path('accounts/', include('apps.accounts.urls', namespace='accounts')),
    path('academy/', include('apps.learning.urls', namespace='learning')),
    path('explorer/', include('apps.explorer.urls', namespace='explorer')),
    path('ecosystem/', include('apps.ecosystem.urls', namespace='ecosystem')),
    path('games/', include('apps.games.urls', namespace='games')),
    path('quizzes/', include('apps.quizzes.urls', namespace='quizzes')),
    path('gamification/', include('apps.gamification.urls', namespace='gamification')),
    path('missions/', include('apps.missions.urls', namespace='missions')),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
