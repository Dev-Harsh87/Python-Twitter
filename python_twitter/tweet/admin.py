from django.contrib import admin

# Register your models here.

from .models import Tweet

class TweetAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'created_at', 'updated_at')
    search_fields = ('title', 'content', 'user__username')
    list_filter = ('created_at', 'updated_at')

admin.site.register(Tweet, TweetAdmin)