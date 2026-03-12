from django.urls import path
from django.urls import re_path
from orbit.views import *


urlpatterns = [

    path('home/', HomePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('about-skills/', AboutSkillAPI.as_view(), name='about-skills'),
    path('category/', CategryAPI.as_view(), name='category'),
    path('portfolio/', PortfolioAPI.as_view(), name='portfolio'),
    path('service/', ServiceAPi.as_view(), name='service'),
    path('resume/', ResumePhotoAPI.as_view(), name='resme'),
    path('experience/', ExperienceAPI.as_view(), name='experience'),
    path('education/', EducationAPI.as_view(), name='education'),
    path('clients/', ClientAPI.as_view(), name='clients'),
    path('blog-posts/', BlogPostAPI.as_view(), name='blog-posts'),
    path('contact/', ContactAPI.as_view(), name='contact'),
]
