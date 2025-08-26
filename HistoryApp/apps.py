from django.apps import AppConfig

class HistoryAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'HistoryApp'

    def ready(self):
        import HistoryApp.signals
