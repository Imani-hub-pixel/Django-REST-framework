from rest_framework import serializers
from .models import BookModel

#ModelSerializer automatically generates fields based on the model
#fields-specifies which model fields to expose via the api
class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model=BookModel
        fields=['id','title','author','publish_date']