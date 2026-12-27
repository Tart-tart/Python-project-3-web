from django.contrib import admin

from .models import BlogPost, GuestbookEntry, Project


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "date_added")
    list_filter = ("owner", "date_added")
    search_fields = ("title", "text")
    date_hierarchy = "date_added"


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "date_added")
    list_filter = ("owner", "date_added")
    search_fields = ("title", "description")


@admin.register(GuestbookEntry)
class GuestbookEntryAdmin(admin.ModelAdmin):
    list_display = ("author", "short_text", "date_added")
    list_filter = ("author", "date_added")
    search_fields = ("text",)

    @admin.display(description="text")
    def short_text(self, obj):
        return obj.text[:40]