from rest_framework import serializers
from .models import *



class HomeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Home
        fields = ('page_title','two_letter_of_name','photo','name','job')



class AboutSerializer(serializers.ModelSerializer):
    class Meta:
        model = About
        fields = ('photo','title','content')

class AboutSkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutSkills
        fields = ('about','name','percent')
    def validate_name(self,value):
        if AboutSkills.objects.filter(name=value).exists():
            raise serializers.ValidationError('This skill already exists')
        return value

class  CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Categories
        fields = ('title',)

class PortfolioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Portfolio
        fields = ('photo','name','category')

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Services
        fields = ('image','name','body')
    def validate_name(self,value):
        if Services.objects.filter(name=value).exists():
            raise serializers.ValidationError('This service already exists')
        return value

class ResumePhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResumePhoto
        fields = ('photo',)

class ExperienceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Experience
        fields = ('job','company','job_type','location','start_date','end_date')
    def validate_job(self,value):
        if Experience.objects.filter(job=value).exists():
            raise serializers.ValidationError('This job already exists')
        return value

class EducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Education
        fields = ('degree','university','start_date','end_date')


class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Clients
        fields = ('image','body','name','company','company_url')

class BlogPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPosts
        fields = '__all__'

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ('name','surname','email','message')












