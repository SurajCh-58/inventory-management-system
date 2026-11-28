
from django.contrib import admin
from django.contrib.auth.admin import GroupAdmin as BaseGroupAdmin
from django.contrib.auth.models import Group

from unfold.admin import ModelAdmin
from unfold.forms import (
    AdminPasswordChangeForm,
    UserChangeForm,
    UserCreationForm,
)

from account.models import Profile, User
from allauth.account.models import EmailAddress


# Unregister default admin models
admin.site.unregister(Group)
admin.site.unregister(EmailAddress)


@admin.register(Group)
class GroupAdmin(BaseGroupAdmin, ModelAdmin):
    pass


@admin.register(User)
class UserAdmin(ModelAdmin):
    list_display = [
        'username',
        'full_name',
        'email',
        'is_active',
        'is_staff',
        'is_superuser',
    ]

    form = UserChangeForm
    add_form = UserCreationForm
    change_password_form = AdminPasswordChangeForm


@admin.register(Profile)
class ProfileAdmin(ModelAdmin):
    list_display = [
        'user',
        'profile_image',
        'address',
        'contact',
    ]
