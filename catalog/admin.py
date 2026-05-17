from django.contrib import admin
from .models import Categorie, Livre

# هاد الجزء اختياري ولكن كيخلي الجدول يبان ناضي ومنظم
class LivreAdmin(admin.ModelAdmin):
    list_display = ('titre', 'prix', 'categorie', 'is_vendu') # السطور لي غيبانو
    list_filter = ('categorie', 'etat') # الفلتر لي غيكون في الجنب
    search_fields = ('titre',) # خانة البحث

# تسجيل الموديلات باش يبانو في الصفحة الرئيسية ديال الآدمين
admin.site.register(Categorie)
admin.site.register(Livre, LivreAdmin)
