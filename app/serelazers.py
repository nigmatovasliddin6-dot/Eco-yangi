# serializers.py
from rest_framework import serializers
from .models import ECO

class ECOSerializer(serializers.ModelSerializer):
    class Meta:
        model = ECO
        fields = '__all__'