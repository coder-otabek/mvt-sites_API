from django.core.paginator import Paginator
from pyexpat.errors import messages
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializer import *
from rest_framework.pagination import PageNumberPagination








class HomeAPI(APIView):
    def get(self, request):
        queryset = Home.objects.all()
        serializer = HomeSerializer(queryset, many=True)
        message = {
            "message" : "success",
            'status' : status.HTTP_200_OK,
            'data' : serializer.data
        }
        return Response(message, status=status.HTTP_200_OK)



class TagAPI(APIView):
    def get(self, request):
        queryset = Tags.objects.all()
        serializer = TagSerializer(queryset, many=True)
        message = {
            "message" : "success",
            'status' : status.HTTP_200_OK,
            'data' : serializer.data
        }
        return Response(message, status=status.HTTP_200_OK)


class ArticleAPI(APIView):
    def get(self, request):
        queryset = Article.objects.all().order_by('-created')
        paginator = PageNumberPagination()
        paginator.page_size = 4
        page = paginator.paginate_queryset(queryset, request)
        serializer = ArticleSerializer(page, many=True)
        message = {
            "message" : "success",
            'status' : status.HTTP_200_OK,
            'data' : serializer.data

        }
        return Response(message, status=status.HTTP_200_OK)


class CommentAPI(APIView):
    def post(self, request):
        serializer = CommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            message = {
                'status' : status.HTTP_201_CREATED,
                "message" : "Comment successfully posted",

            }
            return Response(message, status=status.HTTP_201_CREATED)
    def get(self,request):
        queryset = Comment.objects.all()
        serializer = CommentSerializer(queryset, many=True)
        message = {
            "message" : "success",
            'status' : status.HTTP_200_OK,
            'data' : serializer.data
        }
        return Response(message, status=status.HTTP_200_OK)
class ContactMeAPI(APIView):
    def get(self, request):
        queryset = ContactMe.objects.all()
        serializer = ContactMeSerializer(queryset, many=True)

        message = {
            "message" : "success",
            'status' : status.HTTP_200_OK,
            'data' : serializer.data
        }
        return Response(message, status=status.HTTP_200_OK)


class ContactAPI(APIView):
    def post(self, request):
        serializer = ContactSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            message = {
                'status' : status.HTTP_201_CREATED,
                'message' : 'Contact successfully sent',
            }
            return Response(message, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def get(self, request):
        queryset = Contact.objects.all()
        serializer = ContactSerializer(queryset, many=True)
        message = {
            "message" : "success",
            'status' : status.HTTP_200_OK,
            'data' : serializer.data
        }
        return Response(message, status=status.HTTP_200_OK)

class AboutAPI(APIView):
    def get(self, request):
        queryset = About.objects.all()
        serializer = AboutSerializer(queryset, many=True)
        message = {
            "message" : "success",
            'status' : status.HTTP_200_OK,
            'data' : serializer.data
        }
        return Response(message, status=status.HTTP_200_OK)

class FooterAPI(APIView):
    def get(self, request):
        queryset = Footer.objects.all()
        serializer = FooterSerializer(queryset, many=True)
        message = {
            "message" : "success",
            'status' : status.HTTP_200_OK,
            'data' : serializer.data
        }
        return Response(message, status=status.HTTP_200_OK)




















