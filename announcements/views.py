from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework import status

from .models import Announcement
from .serializers import AnnouncementSerializer




class AnnouncementListCreateView(APIView):
    def get(self,request):
        announcement = Announcement.objects.filter(is_active=True)
        serializer=AnnouncementSerializer(announcement,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def post(self,request):
        serializer=AnnouncementSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

    
class AnnouncementDetailsView(APIView):
    def get(self,request,id):
        announcement=get_object_or_404(Announcement,id=id)
        serializer=AnnouncementSerializer(announcement)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def put(self,request,id):
        announcement=get_object_or_404(Announcement,id=id)
        serializer=AnnouncementSerializer(announcement,data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, id): 
        announcement = get_object_or_404( Announcement, id=id ) 

        serializer = AnnouncementSerializer( announcement, data=request.data, partial=True ) 

        if serializer.is_valid():
            serializer.save() 
            return Response( serializer.data, status=status.HTTP_200_OK ) 
        return Response( serializer.errors, status=status.HTTP_400_BAD_REQUEST )

    def delete(self,request,id):
        announcement=get_object_or_404(Announcement,id=id)
        announcement.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)