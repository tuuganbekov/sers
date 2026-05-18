from rest_framework import serializers

from .models import User

class UserSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField()
    age = serializers.IntegerField()
    is_active = serializers.BooleanField(default=True)
    # created_at = serializers.DateTimeField(read_only=True)
    # updated_at = serializers.DateTimeField(read_only=True)

    def validate(self, attrs):
        print(f"attrs in serializers: {attrs}")
        return attrs

    def validate_age(self, value):
        print(f"value: {value}")
        if not 0 < value <= 120:
            raise serializers.ValidationError("Age must be between 0 and 120")
        return value

    def create(self, validated_data):
        user = User.objects.create(**validated_data)
        return user

    def update(self, instance, validated_data):
        instance.name = validated_data.get("name", instance.name)
        instance.age = validated_data.get("age", instance.age)
        instance.is_active = validated_data.get("is_active", instance.is_active)
        instance.save()
        return instance
    

class UserModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"