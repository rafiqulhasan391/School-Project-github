from django.contrib import admin
from .models import Routine

# Register your models here.




class RoutineAdmin(admin.ModelAdmin):
    list_display = ('day','class_name','subject','teacher','room')
    search_fields = ('day','class_name','teacher')
    list_filter = ('day','class_name')



admin.site.register(Routine,RoutineAdmin)