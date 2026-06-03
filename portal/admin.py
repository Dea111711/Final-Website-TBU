from django.contrib import admin
from .models import (
    Category,
    Article,
    Comment,
    NewsletterSubscriber,
    Application
)

admin.site.register(Category)
admin.site.register(Article)
admin.site.register(Comment)
admin.site.register(NewsletterSubscriber)
admin.site.register(Application)
