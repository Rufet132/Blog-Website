from rest_framework import serializers
from .models import Blogs

class blogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blogs
        fields = ['id', 'image', 'username', 'blog_title', 'text', 'created_at']

        extra_kwargs = {
                'created_at': {'read_only': True} 
            }