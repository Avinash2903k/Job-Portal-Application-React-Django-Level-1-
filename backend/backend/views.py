from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import registerserializer
from django.contrib.auth.models import User
from .models import job, Application
from .serializers import jobserializer, registerserializer
from .serializers import ApplicationSerializer


@api_view(['GET'])
def hello_api(request):
    return Response({'message':'hello from django API'})

@api_view(['POST'])
def register_user(request):
    serializer = registerserializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'user registered successfully!!'}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def basic_login(request):
    username = request.data.get('username')
    password = request.data.get('password')


    try:
        user = User.objects.get(username=username,password=password)
        return Response({'user_id':user.id,'username':user.username,'message':'Login Successful'},status=status.HTTP_200_OK)
    
    except User.DoesNotExist:
        return Response({'message':'Invalid Credential'},status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['GET'])
def job_list(request):
    jobs = job.objects.all()
    serializer =  jobserializer(jobs, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def apply_job(request):
    serializer = ApplicationSerializer(data=request.data)
    job_id= request.data.get('job')
    applicant_id= request.data.get('applicant')
    if Application.objects.filter(job_id=job_id, applicant_id=applicant_id).exists():
        return Response({'message':'you already applied'}, status=status.HTTP_400_BAD_REQUEST)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'Application Submitted'}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)