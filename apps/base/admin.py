from django.contrib import admin

from .models import SiteStats, SiteSettings

admin.site.register(SiteStats)
admin.site.register(SiteSettings)
# Register your models here.
