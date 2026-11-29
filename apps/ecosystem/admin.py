from django.contrib import admin
from .models import FoodChain, FoodChainOrganism, EcosystemScenario

class FoodChainOrganismInline(admin.TabularInline):
    model = FoodChainOrganism
    extra = 3
    fields = ['step_order', 'organism', 'trophic_label', 'energy_transfer_note']

@admin.register(FoodChain)
class FoodChainAdmin(admin.ModelAdmin):
    list_display = ['title', 'habitat', 'order']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [FoodChainOrganismInline]
    search_fields = ['title', 'description']

@admin.register(EcosystemScenario)
class EcosystemScenarioAdmin(admin.ModelAdmin):
    list_display = ['title', 'scenario_type', 'slug']
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ['title', 'description', 'educational_conclusion']
