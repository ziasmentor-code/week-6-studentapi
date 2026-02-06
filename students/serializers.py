# students/serializers.py
from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.Serializer):
    id=serializers.IntegerField(read_only=True)
    name=serializers.CharField(max_length=100)
    age=serializers.IntegerField()
    email=serializers.EmailField()
    def validate_age(self,value):
        if value <5:
            raise serializers.ValidationError("Age must be at least 5")
        return value
    def create(self,validated_data):
        return Student.objects.create(**validated_data)
    
    def update(self,instance,validated_data):
        instance.name=validated_data.get('name',instance.name)
        instance.age=validated_data.get('age',instance.age)
        instance.email=validated_data.get('email',instance.email)
        instance.save()
        return instance
    # class Meta:
    #     model = Student
    #     fields = '__all__'