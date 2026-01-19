from django.db import models
from members.models import Member

# Create your models here.




DAY = (

        ('sunday','Sunday'),
        ('monday','Monday'),
        ('tuesday','Tuesday'),
        ('wednesday','Wednesday'),
        ('thursday','Thursday'),


      )



class Routine(models.Model):
    day = models.CharField(max_length=50,choices= DAY)
    class_name = models.CharField(max_length=200,help_text= 'e.g, class-10 A, HSC- Science')
    subject = models.CharField(max_length=100)
    teacher = models.ForeignKey(
    Member, 
    on_delete = models.SET_NULL,
    related_name = 'routine',
    limit_choices_to = {'member_type' : 'teacher'},
    null= True,
    blank = True
    )
    start_time = models.TimeField()
    end_time = models.TimeField()
    room = models.CharField(max_length=100, blank =True, null=True,)

    class Meta:
        ordering = ['day','start_time']

    def __str__(self):
        return f"{self.class_name} - {self.subject} ({self.day})"