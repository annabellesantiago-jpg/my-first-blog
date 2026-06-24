from django.contrib import admin
from django.utils import timezone
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_date', 'published_date')
    list_filter = ('created_date', 'published_date', 'author')
    search_fields = ('title', 'text')
    exclude = ('published_date',)

    def save_model(self, request, obj, form, change):
        if obj.published_date is None:
            obj.published_date = timezone.now()
        super().save_model(request, obj, form, change)