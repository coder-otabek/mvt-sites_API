from packaging.tags import Tag
from rest_framework import serializers
from .models import *




class HomeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Home
        fields = ('page_title','name_part1','name_part2','name_part3','bio_title','bio_content','photo','full_name','description','twitter','facebook','instagram')




class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tags
        fields = ('tag_name',)



class ArticleSerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True,read_only=True)
    class Meta:
        model = Article
        fields = ('tags','image','title','description','how_it_works','created')





class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ('article','full_name','email','message','created')


class ContactMeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMe
        fields=("id",'address','phone','email','website','website_link')

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ('full_name','email','subject','message')

class AboutSerializer(serializers.ModelSerializer):
    class Meta:
        model = About
        fields = ('title','description','how_i_work')




class FooterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Footer
        fields = ('address','phone','telegram')









