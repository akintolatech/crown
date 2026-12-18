from rest_framework import serializers
from account.models import Profile

class ExploreProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username")
    account_status = serializers.CharField(source="get_account_status", read_only=True)
    photo = serializers.SerializerMethodField()

    class Meta:
        model = Profile
        fields = [
            "id",
            "username",
            "account_status",
            "photo",
        ]   

    def get_photo(self, obj):
        request = self.context.get("request")

        if obj.photo and hasattr(obj.photo, "url"):
            if request:
                return request.build_absolute_uri(obj.photo.url)
            return obj.photo.url

        return None

