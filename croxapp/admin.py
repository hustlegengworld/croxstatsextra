from django.contrib import admin
from .models import HeroSection,Category,SubCategory,Video,NewsPost,GameMode

# Register your models here.
admin.site.register(HeroSection)
admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(Video)
admin.site.register(NewsPost)
admin.site.register(GameMode)
