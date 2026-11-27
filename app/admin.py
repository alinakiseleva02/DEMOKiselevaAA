from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import UserWithPhone, Request, Service, Review

@admin.register(UserWithPhone)
class UserWithPhoneAdmin(UserAdmin):
    list_display = ('username', 'first_name', 'last_name', 'phone', 'email')
    search_fields = ('username', 'email', 'last_name')
    fieldsets = UserAdmin.fieldsets + (
        ('Доп. инфо', {'fields': ('birth_date', 'phone')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Доп. инфо', {'fields': ('first_name', 'last_name', 'email', 'birth_date', 'phone')}),
    )

@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'service', 'start_date', 'status', 'payment_method', 'created_at')
    list_filter = ('status', 'service', 'payment_method', 'created_at') 
    search_fields = ('user__username', 'user__phone', 'user__last_name')
    list_editable = ('status',) 
    date_hierarchy = 'created_at' 
    raw_id_fields = ('user', 'service')

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'duration')
    search_fields = ('name',)

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('request', 'created_at')
    raw_id_fields = ('request',)