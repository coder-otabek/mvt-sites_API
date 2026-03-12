from rest_framework import serializers

from .models import *





class HomeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Home
        fields = ('bg.photo', 'title','body','twitter','facebook','instagram','address','phone','email')


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ('article','full_name','email','message','created')

class ArticleSerializer(serializers.ModelSerializer):

    comments = CommentSerializer(many=True, read_only=True)
    class Meta:
        model = Article
        fields = ('photo','title','body','twitter','facebook','instagram','created_at','comments')


class AboutSerializer(serializers.ModelSerializer):
    class Meta:
        model = About
        fields = ('title','body','photo','video','mission','vision','value')




class ContactUsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactUs
        fields = ('name','email','subject','message')




class  SiteSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteSettings
        fields = ('site_name','logo_text','footer_about','address','phone'
                  ,'email','updated_at')



class SocialLinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialLink
        fields = ('settings','twitter','facebook','instagram')

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ('name','email','subject','message')












