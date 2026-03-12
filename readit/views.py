from django.shortcuts import render
from rest_framework import status, request

from .serializer import *
from rest_framework.views import APIView
from rest_framework.response import Response




class HomeAPIView(APIView):
    def get(self, request):
        try:
            queryset = Home.objects.filter(is_active=True)
            serializer = HomeSerializer(queryset, many=True)
            message = {
                'status': status.HTTP_200_OK,
                'data': serializer.data

            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'data': serializer.errors
            }
            return Response(message, status=status.HTTP_400_BAD_REQUEST)
class ArticleAPIView(APIView):
    def get(self, request):
        try:
            queryset = Article.objects.filter(is_active=True)
            serializer = ArticleSerializer(queryset, many=True)
            message = {
                'status': status.HTTP_200_OK,
                'data': serializer.data

            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'data': serializer.errors
            }
            return Response(message, status=status.HTTP_400_BAD_REQUEST)

class AboutAPIView(APIView):
    def get(self, request):
        try:
            queryset = About.objects.filter(is_active=True)
            serializer = AboutSerializer(queryset, many=True)
            message = {
                'status': status.HTTP_200_OK,
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'data': serializer.errors
            }
            return Response(message, status=status.HTTP_400_BAD_REQUEST)


class ContactUsAPIView(APIView):
    def get(self, request):
        try:
            queryset = ContactUs.objects.filter(is_active=True)
            serializer = ContactUsSerializer(queryset, many=True)
            message = {
                'status': status.HTTP_200_OK,
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message={
                'data': serializer.errors
            }
            return Response(message, status=status.HTTP_400_BAD_REQUEST)

class ContactAPIView(APIView):
    def post(self, request):
        serializer = ContactSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        message = {
            'message': 'Kontakt muvaffaqiyatli yaratildi',
            'status': status.HTTP_201_CREATED,
            'data': serializer.data

        }
        return Response(message, status=status.HTTP_201_CREATED)

class SiteSettingsAPIView(APIView):
    def get(self, request):
        try:
            queryset = SiteSettings.objects.filter(is_active=True)
            serializer = SiteSettingsSerializer(queryset, many=True)
            message = {
                'status': status.HTTP_200_OK,
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'data': serializer.errors
            }
            return Response(message, status=status.HTTP_400_BAD_REQUEST)
class SocialLinkAPIView(APIView):
    def get(self, request):
        try:
            queryset = SocialLink.objects.filter(is_active=True)
            serializer = SocialLinkSerializer(queryset, many=True)
            message = {
                'status': status.HTTP_200_OK,
                'data': serializer.data
            }
            return Response(message, status=status.HTTP_200_OK)
        except:
            message = {
                'data': serializer.errors
            }
            return Response(message, status=status.HTTP_400_BAD_REQUEST)
class CommentAPIView(APIView):
    def post(self):
        serializer = CommentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        message = {
            'message' : "Komentariya muvaffaqiyatli yuborildi"
        }
        return Response(message, status=status.HTTP_201_CREATED)


























