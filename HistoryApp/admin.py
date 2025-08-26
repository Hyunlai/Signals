from django.contrib import admin
from .models import History

@admin.register(History)
class HistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'method', 'tweet', 'date', 'summary')
    list_filter = ('method', 'date', 'user')
    search_fields = ('user__username', 'tweet__title', 'summary')
