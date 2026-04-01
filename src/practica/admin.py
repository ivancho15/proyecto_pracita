from django.contrib import admin

# Register your models here.
from practica import models

#admin.site.register(models.Evento)
#admin.site.register(models.Participante)

@admin.register(models.Evento)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "fecha")
    search_fields = ("nombre",)
    date_hierarchy = ("fecha")

@admin.register(models.Participante)
class ParticipanteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "evento", "monto_aportado")
    list_filter = ("evento",)
    
