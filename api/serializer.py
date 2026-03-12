from rest_framework import serializers
from .models import *



class HomeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Home
        fields = ('page_title','first_letter','last_part','name')


class HomeJobSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomeJob
        fields = ('owner','job')

class AboutSerializer(serializers.ModelSerializer):
    class Meta:
        model = About
        fields = ('photo','description','full_name','date_of_birth','address','email','phone','project_count','cv_url')



class ResumeEducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResumeEducation
        fields = ('date','degree','university','description')

class ResumeExperienceSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResumeExperience
        fields = ('date','job','company','description')

class ResumeSkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResumeSkill
        fields = ('title','percentage')


class ResumeSkill2Serializer(serializers.ModelSerializer):
    class Meta:
        model = ResumeSkill2
        fields = ('title','percentage')
class ResumeAwardSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResumeAwards
        fields = ('date','award','company','description')





class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ('photo','title','description')

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ('service','photo','title')

class ProjectsListSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectsList
        fields = ('awards','complete_projects','happy_clients','cups_of_coffe')

class ContactMeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMe
        fields = ('adress','number','email','website','website_url')




class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ('name','email','subject','message')
    def validate_email(self,value):
        if Contact.objects.filter(email=value).exists():
            message = 'This email address  already exists.'
            raise serializers.ValidationError({'message': message})
        return value


class BlogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = ('photo','title','created','body')


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ('blog','full_name','email','message')
    def validate_email(self,value):
        if Comment.objects.filter(email=value).exists():
            message = 'This email address  already exists.'
            raise serializers.ValidationError({'message': message})
        return value

class FooterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Footer
        fields = ('twitter','facebook','instagram','address','phone_number','email')



















