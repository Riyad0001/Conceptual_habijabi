from django.shortcuts import render
from .models import Post
from .serializers import PostSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.http import Http404
from .permissons import IsAuthorOrReadOnly
# Create your views here.

class PostList(APIView):
    permission_classes=[IsAuthorOrReadOnly]
    def get(self,request,format=None):
        print("Inside The get inPostlist")
        posts=Post.objects.all()
        serializer=PostSerializer(posts,many=True)
        return Response(serializer.data)
    def post(self,request,format=None):
        print("Inside The post inPostlist")
        serializer=PostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.data)
class PostDetail(APIView):
    permission_classes=[IsAuthorOrReadOnly]

    def get_object(self,pk):
        try:
            return Post.objects.get(pk=pk)
        except Post.DoesNotExist:
            raise Http404
    def get(self,request,pk,format=None):
        print("Inside The postdetail get")
        post=self.get_object(pk)
        serializer=PostSerializer(post)
        return Response(serializer.data)
    def put(self,request,pk,format=None):
        print("Inside put inPosDetail")
        post=self.get_object(pk)
        serializer=PostSerializer(post,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
    def delet(self,request,pk,format=None):
        print("Inside delet in postdetail")
        post=self.get_object(pk)
        post.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
