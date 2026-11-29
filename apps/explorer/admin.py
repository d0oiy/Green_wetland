from django.contrib import admin
from .models import Habitat, OrganismCategory, Organism

@admin.register(Habitat)
class HabitatAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'threat_level', 'color_code']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description', 'characteristics']

@admin.register(OrganismCategory)
class OrganismCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Organism)
class OrganismAdmin(admin.ModelAdmin):
    list_display = ['name', 'scientific_name', 'category', 'habitat', 'trophic_level', 'conservation_status', 'is_featured']
    list_filter = ['category', 'habitat', 'trophic_level', 'conservation_status', 'is_featured']
    search_fields = ['name', 'local_name', 'scientific_name', 'physical_characteristics', 'ecological_role']
    prepopulated_fields = {'slug': ('name',)}
