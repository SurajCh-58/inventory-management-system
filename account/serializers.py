from rest_framework import serializers
from account.models import User,Profile
from django.db import transaction

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username','full_name','email']
        read_only_fields=['email']

        def validate_username(self,username):
            existing_user=User.objects.filter(username__iexact=username).exclude(pk=self.instance.pk)
            if existing_user.exists():
                raise serializers.ValidationError("username is already taken.")
            return username

class ProfileSerializer(serializers.ModelSerializer):
    user=UserSerializer()
    class Meta:
        model=Profile
        fields=['user','profile_image','address','contact']

        def update(self,instance,validated_data):
            user_data=validated_data.pop('user',{})
            with transaction.atomic():
                user=instance.user
                for attr,value in user_data.items():
                    setattr(user,attr,value)
                if user_data:
                    user.save()
                instance=super().update(instance,validated_data)

            return instance
        