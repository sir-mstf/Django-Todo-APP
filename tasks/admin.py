from django.contrib import admin
from . import models

# Register your models here.


class TaskAdmin(admin.ModelAdmin):
    # model = models.Todo
    list_display = ('title', 'status', 'owner')
    list_filter = ('status', )
    search_fields = ('title', 'status')

    def save_model(self, request, obj, form, change):
        obj.author = request.user
        return super().save_model(request, obj, form, change)


admin.site.register(models.Todo, TaskAdmin)
