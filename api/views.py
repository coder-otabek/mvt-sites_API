from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializer import *



class HomeAPIView(APIView):
    def get(self, request):
        try:
            queryset = Home.objects.filter(is_active=True)
            serializer = HomeSerializer(queryset, many=True)
            message = {
                'message': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'message': 'error',
            }
            return Response(message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class HomeJobAPIView(APIView):
    def get(self, request):
        try:
            queryset = HomeJob.objects.all()
            serializer = HomeJobSerializer(queryset, many=True)
            message = {
                'message': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'message': 'error',
            }
            return Response(message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class AboutAPIView(APIView):
    def get(self, request):
        try:
            queryset = About.objects.filter(is_active=True)
            serializer = AboutSerializer(queryset, many=True)
            message = {
                'message': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'message': 'error',
            }
            return Response(message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class ResumeEducationAPIView(APIView):
    def get(self, request):
        try:
            queryset = ResumeEducation.objects.filter(is_active=True)
            serializer = ResumeEducationSerializer(queryset, many=True)
            message = {
                'message': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'message': 'error',

            }
            return Response(message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
class ResumeExperienceAPIView(APIView):
    def get(self, request):
        try:
            queryset = ResumeExperience.objects.filter(is_active=True)
            serializer = ResumeExperienceSerializer(queryset, many=True)
            message = {
                'message': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'message': 'error',
            }
            return Response(message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
class ResumeSkillAPIView(APIView):
    def get(self, request):
        try:
            queryset = ResumeSkill.objects.filter(is_active=True)
            serializer = ResumeSkillSerializer(queryset, many=True)
            message = {
                'message': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'message': 'error',
            }
            return Response(message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
class ResumeSkill2APIView(APIView):
    def get(self, request):
        try:
            queryset = ResumeSkill2.objects.filter(is_active=True)
            serializer = ResumeSkill2Serializer(queryset, many=True)
            message = {
                'message': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'message': 'error',
            }
            return Response(message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
class ResumeAwardsAPIView(APIView):
    def get(self, request):
        try:
            queryset = ResumeAwards.objects.filter(is_active=True)
            serializer = ResumeAwardSerializer(queryset, many=True)
            message = {
                'message': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'message': 'error',
            }
            return Response(message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
class  ServiceAPIView(APIView):
    def get(self, request):
        try:
            queryset = Service.objects.filter(is_active=True)
            serializer = ServiceSerializer(queryset, many=True)
            message = {
                'message': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'message': 'error',
            }
            return Response(message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
class ProjectAPIView(APIView):
    def get(self, request):
        try:
            queryset = Project.objects.filter(is_active=True)
            serializer = ProjectSerializer(queryset, many=True)
            message = {
                'message': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'message': 'error',

            }
            return Response(message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ProjectsListAPIView(APIView):
    def get(self, request):
        try:
            queryset = ProjectsList.objects.filter(is_active=True)
            serializer = ProjectsListSerializer(queryset, many=True)
            message = {
                'message': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'message': 'error',
            }
            return Response(message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
class ContactMeAPIView(APIView):
    def get(self, request):
        try:
            queryset = ContactMe.objects.filter(is_active=True)
            serializer = ContactMeSerializer(queryset, many=True)
            message = {
                'message': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'message': 'error',
            }
            return Response(message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
class BlogAPIView(APIView):
    def get(self, request):
        try:
            queryset = Blog.objects.filter(is_active=True)
            serializer = BlogSerializer(queryset, many=True)
            message = {
                'message': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'message': 'error',
            }
            return Response(message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class FooterAPIView(APIView):
    def get(self, request):
        try:
            queryset = Footer.objects.filter(is_active=True)
            serializer = FooterSerializer(queryset, many=True)
            message = {
                'message': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'message': 'error',
            }
            return Response(message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class CommentAPIView(APIView):
    def post(self, request):
        serializer = CommentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "success", "data": serializer.data},
                status=status.HTTP_201_CREATED
            )
        return Response(
            {"message": "Validatsiya xato", "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )
class ContactAPIView(APIView):
    def post(self, request):
        serializer = ContactSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            message = {
                'message': 'Kontakt muvaffaqiyatli yuborildi',
            }
            return Response(message, status=status.HTTP_201_CREATED)
        message = {
            'message': 'Kontakt yuborishda xatolik',
            'errors': serializer.errors
        }
        return Response(message, status=status.HTTP_400_BAD_REQUEST)

    def get(self,request):
        try:
            queryset = Contact.objects.all()
            serializer = ContactSerializer(queryset, many=True)
            message = {
                'message': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            queryset = Contact.objects.all()
            serializer = ContactSerializer(queryset, many=True)
            message = {
                'message': 'error',
                'errors': serializer.errors
            }
            return Response(message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
