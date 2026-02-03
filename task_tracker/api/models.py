from django.db import models
import uuid
from datetime import datetime, date
# Create your models here.


class UserModel(models.Model):
    
    user_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    username = models.CharField(max_length=20)
    password = models.CharField(max_length=20)
    
    def __str__(self):
        return '{},{},{}'.format(self.user_id,self.username, self.password)
    
class Task(models.Model):
    status_choice = [('inprogress','Inprogress'),
                     ('todo','ToDo'),
                     ('completed', 'Completed')]
    title = models.CharField(max_length=20)
    description = models.CharField(max_length=100)
    task_status = models.CharField(choices=status_choice,max_length=20,default='Inprogress')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return '{},{},{},{}'.format(self.title,self.description,self.task_status)
    
    
    
    
    
    