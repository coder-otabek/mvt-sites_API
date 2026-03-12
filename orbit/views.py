from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from . serializer import *













class HomePageView(APIView):
    def get(self, request):
        queryset = Home.objects.all()
        serializer_class = HomeSerializer(queryset, many=True)
        message = {
            'status': 'success',
            'data': serializer_class.data
        }
        return Response(message, status=status.HTTP_200_OK)

class AboutPageView(APIView):
    def get(self, request):
        queryset = About.objects.all()
        serializer_class = AboutSerializer(queryset, many=True)
        message = {
            'status': 'success',
            'data': serializer_class.data
        }
        return Response(message, status=status.HTTP_200_OK)


class AboutSkillAPI(APIView):
    def get(self, request):
        queryset = AboutSkills.objects.all()
        serializer_class = AboutSkillSerializer(queryset, many=True)
        message = {
            'status': 'success',
            'data': serializer_class.data
        }
        return Response(message, status=status.HTTP_200_OK)

class CategryAPI(APIView):
    def get(self, request):
        queryset= Categories.objects.all()
        serializer_class = CategorySerializer(queryset,many=True)
        message = {
            'status': 'success',
            'data': serializer_class.data
        }
        return Response(message, status=status.HTTP_200_OK)


class PortfolioAPI(APIView):
    def get(self, request):
        queryset = Portfolio.objects.all()
        serializer_class = PortfolioSerializer(queryset, many=True)
        message = {
            'status': 'success',
            'data': serializer_class.data
        }
        return Response(message, status=status.HTTP_200_OK)


class ServiceAPi(APIView):
    def get(self, request):
        queryset = Services.objects.all()
        serializer_class = ServiceSerializer(queryset,many=True)
        message = {
            'status': 'success',
            'data': serializer_class.data
        }
        return Response(message, status=status.HTTP_200_OK)



class ResumePhotoAPI(APIView):
    def get(self, request):
        queryset = ResumePhoto.objects.all()
        serializer_class = ResumePhotoSerializer(queryset,many=True)
        message = {
            'status': 'success',
            'data': serializer_class.data
        }
        return Response(message, status=status.HTTP_200_OK)



class ExperienceAPI(APIView):
    def get(self, request):
        queryset = Experience.objects.all()
        serializer_class = ExperienceSerializer(queryset,many=True)
        message = {
            'status': 'success',
            'data': serializer_class.data
        }
        return Response(message, status=status.HTTP_200_OK)




class EducationAPI(APIView):
    def get(self, request):
        queryset = Education.objects.all()
        serializer_class = EducationSerializer(queryset,many=True)
        message = {
            'status': 'success',
            'data': serializer_class.data
        }
        return Response(message, status=status.HTTP_200_OK)


class ClientAPI(APIView):
    def get(self, request):
        queryset = Clients.objects.all()
        serializer_class = ClientSerializer(queryset,many=True)
        message = {
            'status': 'success',
            'data': serializer_class.data
        }
        return Response(message, status=status.HTTP_200_OK)


class BlogPostAPI(APIView):
    def get(self, request):
        queryset = BlogPosts.objects.all()
        serializer_class = BlogPostSerializer(queryset,many=True)
        message = {
            'status': 'success',
            'data': serializer_class.data
        }
        return Response(message, status=status.HTTP_200_OK)





class ContactAPI(APIView):
    def post(self, request):
        serializer = ContactSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            message = {
                'status': 'success',
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)