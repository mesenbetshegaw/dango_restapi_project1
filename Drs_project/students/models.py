from django.db import models

# Create your models here.
class Student(models.Model):
    Student_id = models.CharField( max_length=20)
    name = models.CharField(max_length=100)
    branch = models.CharField(max_length=100)
    roll_no = models.CharField(max_length=50)
    email = models.EmailField(max_length=100)
    age = models.IntegerField()
    section = models.CharField(max_length=50)
    phone_no = models.CharField(max_length=50)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # class Meta:
    #     db_table = "student"
    #     ordering = ['name']
    #     verbose_name_plural = "Students"
    #     unique_together = ('Student_id','email')
    #     index_together = ['roll_no', 'section']
    #     verbose_name = "Student"
    #     def full_name(self):
    #         return "%s %s" % (self.name, self.branch)
        
     
    def __str__(self):
        return self.name