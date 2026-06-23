from django.shortcuts import render
from django.contrib import admin
from .models import SiteStats, SiteSettings

@admin.register(SiteStats)
class SiteStatsAdmin(admin.ModelAdmin):
    list_display = 'str'

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = 'str'
