from django.urls import path
from .views import *


urlpatterns = [
    path('home/', HomeAPIView.as_view(), name='home'),
    path('homejob/',HomeJobAPIView.as_view(),name='homejob'),
    path('about/',AboutAPIView.as_view(),name='about'),
    path('resume-education/',ResumeEducationAPIView.as_view(),name='resume-education'),
    path('resume-experience/',ResumeExperienceAPIView.as_view(),name='resume-experience'),
    path('resume-skill/',ResumeSkillAPIView.as_view(),name='resume-skill'),
    path('resume-skill2/',ResumeSkill2APIView.as_view(),name='resume-skill2'),
    path('resume-awards/',ResumeAwardsAPIView.as_view(),name='resume-awards'),
    path('service/',ServiceAPIView.as_view(),name='service'),
    path('project/',ProjectAPIView.as_view(),name='project'),
    path('project-list/',ProjectsListAPIView.as_view(),name='project-list'),
    path('contact-me/',ContactMeAPIView.as_view(),name='contact-me'),
    path('blog/',BlogAPIView.as_view(),name='blog'),
    path('footer/',FooterAPIView.as_view(),name='footer'),
    path('comment/',CommentAPIView.as_view(),name='comment'),
    path('contact/',ContactAPIView.as_view(),name='contact'),

]