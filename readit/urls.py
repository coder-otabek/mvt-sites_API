from django.urls import path
from .views import *


urlpatterns = [

    path('home/', HomeAPIView.as_view(), name='home'),
    path('article/', ArticleAPIView.as_view(), name='article'),
    path('about/', AboutAPIView.as_view(), name='about'),
    path('contact/', ContactAPIView.as_view(), name='contact'),
    path('contact-us/', ContactUsAPIView.as_view(), name='contact-us'),
    path('sitesettings/', SiteSettingsAPIView.as_view(), name='sitesettings'),
    path('social-links/', SocialLinkAPIView.as_view(), name='social-links'),
    path('comments/', CommentAPIView.as_view(), name='comments'),

]
