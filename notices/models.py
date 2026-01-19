from django.db import models

# Create your models here.

NOTICE_TYPE=(

    ('holiday','Holiday'),
    ('exam','Exam'),
    ('administrative','Administrative'),


)

DEPARTMENT_TYPE=(

    ('english','English'),
    ('bangla','Bangla'),
    ('physics','Physics'),
    ('chemistry','Chemistry'),
    ('geography','Geography'),

)
class Notice(models.Model):
    notice_type = models.CharField(max_length=15,choices= NOTICE_TYPE)
    department_type = models.CharField(max_length=20,choices = DEPARTMENT_TYPE )
    name = models.CharField(max_length=200)
    photo = models.ImageField(upload_to='notices_photo')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name