from rest_framework import serializers
from .models import Patient
from datetime import date

class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = ["id","created_by","name","dob","contact_number","notes","created_at"]
        read_only_fields = ["id","created_by","created_at"]

    def validate_dob(self, value):
        if value > date.today():
            raise serializers.ValidationError("DOB cannot be in the future.")
        return value
