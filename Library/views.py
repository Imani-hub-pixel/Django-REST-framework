from django.shortcuts import render
from rest_framework import viewsets
from .models import BookModel
from .serializers import BookSerializer

# Create your views here.
class BookViewSet(viewsets.ModelViewSet):
    queryset=BookModel.objects.all()
    serializer_class=BookSerializer

#ModelViewSet provides list,retrieve,create,update and destroy actions
#queryset defines set of objects available via the api
#serializer_class tells the DRF which serializer to use for converting model instances to/from JSON