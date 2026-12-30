from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
    def validate_rollno(self, value):
      if value <= 0:
        raise serializers.ValidationError("Roll number must be positive.")
      return value
    def validate(self, data):
      if data.get('name') == 'Test' and data.get('course') == 'Python':
        raise serializers.ValidationError(
            "Test cannot be registered for Python."
        )
      return data