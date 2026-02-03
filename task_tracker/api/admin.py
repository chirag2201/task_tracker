from django.contrib import admin
from .models import Task,UserModel

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'task_status','description')
    list_filter = ('task_status',)
    search_fields = ('title', 'description')
    
    
@admin.register(UserModel)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id','user_id','username','password')
    list_filter = ('username',)
    search_fields = ('username',)