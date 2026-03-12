from django.urls import path
from .views import *





urlpatterns = [

    path('home/',HomeAPI.as_view(),name='home'),
    path('tag/',TagAPI.as_view(),name='tag'),
    path('article/',ArticleAPI.as_view(),name='article'),
    path('comment/',CommentAPI.as_view(),name='comment'),
    path('contact-me/',ContactMeAPI.as_view(),name='contact-me'),
    path('contact/',ContactAPI.as_view(),name='contact'),
    path('about/',AboutAPI.as_view(),name='about'),
    path('footer/',FooterAPI.as_view(),name='footer'),

]

