from rest_framework import serializers
from django.contrib.auth.models import User
from .models import job,Application

class registerserializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=True)
    class Meta:
        model = User
        fields = ['username','email','password']

class jobserializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField()    
    class Meta:
        model = job 
        fields = '__all__'

class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields="__all__"
