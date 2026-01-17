from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Account

@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'full_name',
        'email',
        'phone',
        'city',
        'state',
        'is_active',
        'created_at'
    )

    list_filter = (
        'is_active',
        'city',
        'state',
        'created_at'
    )

    search_fields = (
        'user__username',
        'full_name',
        'email',
        'phone',
        'city',
        'state'
    )

    readonly_fields = ('created_at',)

    fieldsets = (
        ('User Info', {
            'fields': ('user', 'full_name', 'email', 'phone', 'profile_pic')
        }),
        ('Address Info', {
            'fields': ('address_line', 'city', 'state', 'pincode')
        }),
        ('Status', {
            'fields': ('is_active', 'created_at')
        }),
    )
