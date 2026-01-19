from django.contrib import admin
from .models import Notice

# Register your models here.



# Register your models here.
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('notice_type','department_type','name','photo')
    search_Fields = ('name','department')
    list_filter = ('notice_type','department_type')

admin.site.register(Notice,NoticeAdmin)