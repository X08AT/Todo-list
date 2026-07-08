from django.contrib import admin

from todo.models import Tag, Task


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name',]
    search_fields = ['name',]


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['content','created_at','deadline','is_done', "get_tags"]
    search_fields = ['content',]
    list_filter = ['deadline','is_done']
    date_hierarchy = 'created_at'

    @admin.display(description="tags")
    def get_tags(self, obj):
        return ", ".join([tag.name for tag in obj.tags.all()])

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        return queryset.prefetch_related('tags')
