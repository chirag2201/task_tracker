# from django.shortcuts import render
from rest_framework.response import Response
from .models import UserModel,Task
from rest_framework import status
from rest_framework.views import APIView
from .serializer import TaskSerializer, UserSerializer
from jwt import *
from django.core.mail import send_mail,EmailMultiAlternatives
from datetime import datetime
from django.shortcuts import get_object_or_404
# Create your views here.

import requests




class CreateUserAPIVIew(APIView):
    
    def post(self, request):
        
        data = request.data
        
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return Response({'msg':f'Required fields are missing - username and password','status':False},status=status.HTTP_400_BAD_REQUEST)

        create_user = UserModel.objects.create(
            username = username,
            password = password
        )
        
        user_data = UserSerializer(create_user)
        # sendemail = send_email("abhijeet.muyal@meon.co.in", "Credentials", str(user_data.data))
        # print('send_email--->',sendemail)
        return Response({'msg':'user created successfully','status':True,'data':user_data.data,'user_creation_timestamp':str(datetime.now())},status=status.HTTP_201_CREATED)
    
    
    
    def get(self, request,id=None):
        
        # data = request.data
        if request.method == 'GET' and id is None:
            users= UserModel.objects.all()
            user_data = UserSerializer(users )
            return Response({'msg':'data fetched successfully','status':True,'data':user_data.data},status=status.HTTP_200_OK)
        # return Response({'msg':'method not allowed','status':False},status=status.HTTP_400_BAD_REQUEST)
        try:
            
                users= UserModel.objects.filter(id=id)
                if users.get(id=id):
                    return Response({'msg':'user data deleted for this user'},status=status.HTTP_404_NOT_FOUND)
                
                user_data = UserSerializer(users, )
                return Response({'msg':'data fetched successfully','status':True,'data':user_data.data},status=status.HTTP_200_OK)

            # return Response({'msg':'method not allowed','status':False},status=status.HTTP_400_BAD_REQUEST)
        except UserModel.DoesNotExist:
            return Response({'msg': 'User not found',
                'status': False
            }, status=status.HTTP_404_NOT_FOUND)
        
    # def get(self, request, id):
        
    #     # data = request.data
    #     if request.method == 'GET':
    #         users= UserModel.objects.filter(id=id)
    #         user_data = UserSerializer(users, )
    #         return Response({'msg':'data fetched successfully','status':True,'data':user_data.data},status=status.HTTP_200_OK)
    #     return Response({'msg':'method not allowed','status':False},status=status.HTTP_400_BAD_REQUEST)
    
    
    def delete(self, request, id=None):
        
        if request.method == 'DELETE' and id is None:
            users= UserModel.objects.all()
            user_data = UserSerializer(users)
            users.delete()
            return Response({'msg':'All user data deleted successfully','status':True,'data':user_data.data},status=status.HTTP_200_OK)
        # return Response({'msg':'method not allowed','status':False},status=status.HTTP_400_BAD_REQUEST)
        try:
            
                users= UserModel.objects.filter(id=id)
                user_data = UserSerializer(users )
                users.delete()
                return Response({'msg':f'data deleted successfully for user_id: {id}','status':True,'data':user_data.data},status=status.HTTP_200_OK)
            # return Response({'msg':'method not allowed','status':False},status=status.HTTP_400_BAD_REQUEST)
        except UserModel.DoesNotExist:
            return Response({'msg': 'User not found',
                'status': False
            }, status=status.HTTP_404_NOT_FOUND)
    
class UserTaskCreation(APIView):
    
    def post(self, request, id=None):
        
        data = request.data
        
        title = data.get('title')
        description = data.get('description')
        # task_status = data.get('status')
        
        if not title or not description:
            return Response({'msg':'Required details are missing','status':False}, status=status.HTTP_400_BAD_REQUEST)
        
        if id is not None:
            if Task.objects.filter(id=id).exists():
                return Response(
                    {'msg': f"Task already exists with id {id}. Please create another task.",
                     'status': False},
                    status=status.HTTP_400_BAD_REQUEST
                )
        
        create_task = Task.objects.create(
            title = title,
            description = description,
            # task_status = task_status
        )

        
        task_data = TaskSerializer(create_task, many=True)
        
        
        return Response({'msg':'Task created successfully','status': True, 'data':task_data.data,'task_timestamp':str(datetime.now())},status=status.HTTP_201_CREATED)
    
    
    def get(self, request, id=None):
        
        if request.method == 'GET' and id is None:
            task_data = Task.objects.all()
            task_show = TaskSerializer(task_data,many=True)
            
            return Response({'msg':'Task data fetched successfully','status':True, 'data': task_show.data},status=status.HTTP_200_OK)
        
        
        task_data = Task.objects.filter(id=id)
        task_show = TaskSerializer(task_data,many=True )
        
        return Response({'msg':f'data fetched for user {id}','status':True,'data':task_show.data},status=status.HTTP_200_OK)
        
        
            
    def delete(self, request, id=None):
        
        if request.method == 'DELETE' and id is None:
            task_data = Task.objects.all()
            # task_show = TaskSerializer(task_data, )
            task_data.delete()
            
            return Response({'msg':'All Tasks Deleted successfully','status':True},status=status.HTTP_200_OK)
        
        task_data = Task.objects.filter(id=id)
        task_data.delete()
        
        return Response({'msg':f'Task deleted for user id {id}','status':True},status=status.HTTP_200_OK)
    
    
    
    
# Mark a task as in progress or done

class MarkTaskStatusAPIView(APIView):

    def patch(self, request):
        task_id = request.data.get("task_id")
        task_status = request.data.get("task_status")

        if not task_id or not task_status:
            return Response(
                {"msg": "task_id and task_status are required", "status": False},
                status=status.HTTP_400_BAD_REQUEST
            )

        task = get_object_or_404(Task, id=task_id)

        # Update only status
        task.task_status = task_status
        task.save(update_fields=["task_status"])

        return Response(
            {
                "msg": f"Task marked as {task_status}",
                "status": True,
                "task_id": task.id
            },
            status=status.HTTP_200_OK
        )
        
    def get(self, request, task_status=None,*args,**kwargs):
        if request.method == 'GET' and task_status == None:
            all_task_status = Task.objects.all()
            
            task_status_data = TaskSerializer(all_task_status,many=True)
            
            return Response({'msg':'All task Status received','data':task_status_data.data,'status':True},status=status.HTTP_200_OK)
        
        all_task_status = Task.objects.filter(task_status=task_status)
        task_status_data = TaskSerializer(all_task_status,many=True)
        task_ids = list(all_task_status.values_list('id', flat=True))
        return Response({'msg':f'Task Status received for {task_ids}','data':task_status_data.data,'status':True},status=status.HTTP_200_OK)     
        
