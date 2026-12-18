from rest_framework import serializers

from account.models import Profile




class ProfileSerializer(serializers.ModelSerializer):

    email = serializers.CharField(source='user.email')
    username = serializers.CharField(source='user.username')

    rank = serializers.SerializerMethodField()
    photo = serializers.SerializerMethodField()

    class Meta:
        model = Profile
        fields = [
            'username',
            'email',
            'gems',
            'coins',
            'rank',
            'photo'
        ]

    def get_rank(self, obj):
        return {
            "name": obj.rank.name,
            "level": obj.rank.level,
            "image": obj.rank.image.url if obj.rank.image else None
        }

    def get_photo(self, obj):
        request = self.context.get("request")

        if obj.photo and hasattr(obj.photo, "url"):
            if request:
                return request.build_absolute_uri(obj.photo.url)

            return obj.photo.url

        return None



# class ProfileSerializer(serializers.ModelSerializer):
#
#     email = serializers.CharField(source='user.email')
#     username = serializers.CharField(source='user.username')
#     rank = serializers.SerializerMethodField()
#     photo = serializers.SerializerMethodField()
#
#     class Meta:
#         model = Profile
#         fields = [
#             'username',
#             'email',
#             'gems',
#             'coins',
#             'rank',
#             'photo'
#         ]
#
#     def get_rank(self, obj):
#
#         return {
#             "name": obj.rank.name,
#             "level": obj.rank.level,
#             "image": obj.rank.image.url if obj.rank.image else None
#         }
#
#     def get_photo(self, obj):
#         request = self.context.get("request")
#
#         if obj.photo and hasattr(obj.photo, "url"):
#             if request:
#                 return request.build_absolute_uri(obj.photo.url)
#             return obj.photo.url
#
#         return None


class RequestOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()

class VerifyOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField(max_length=6)

