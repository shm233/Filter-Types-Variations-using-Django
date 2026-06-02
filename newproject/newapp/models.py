from django.db import models

# Create your models here.

class DepartmentModel(models.Model):
    name = models.CharField(max_length=255, null=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f'{self.name}'

class StudentModel(models.Model):
    name = models.CharField(max_length=255, null=True)
    contact = models.CharField(max_length=15,null=True, help_text='Provide Contact Number')
    department = models.ForeignKey(DepartmentModel, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='media/student', null=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f'{self.name}-{self.department}'

class TeacherModel(models.Model):
    name = models.CharField(max_length=255, null=True)
    subject = models.CharField(max_length=255, null=True)
    department = models.ForeignKey(DepartmentModel, on_delete=models.CASCADE)
    
    class Meta:
        ordering = ['name']
        
    def __str__(self):
        return f'{self.name}-{self.department}-{self.subject}'
