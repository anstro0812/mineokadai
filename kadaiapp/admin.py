from django.contrib import admin
from .models import Words
# Register your models here.
class WordsAdmin(admin.ModelAdmin):
    list_display = ('id','word')
    list_display_links = ('id','word')


admin.site.register(Words, WordsAdmin)