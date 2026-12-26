from django.contrib import admin

# Register your models here.
from .models import Rewrite, Style

@admin.register(Style)
class StyleAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active')
    list_filter = ('is_active',)

@admin.register(Rewrite)
class RewriteAdmin(admin.ModelAdmin):
    list_display = ('style', 'user_id', 'created_at')
    list_filter = ('style', 'created_at',)
    readonly_fields = ('created_at',)