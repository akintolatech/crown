from django.contrib import admin
from .models import Profile, User, Rank


# Register your models here.
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('email', 'first_name', 'last_name')


# @admin.register(Profile)
# class ProfileAdmin(admin.ModelAdmin):
#     list_display = ['user', 'phone_number', 'photo']
#     raw_id_fields = ['user']
admin.site.register(Rank)
admin.site.register(Profile)
