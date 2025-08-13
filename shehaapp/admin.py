from django.contrib import admin
from .models import (
    User, Region, District, Ward, Sheha,
    Mother, Father, Child, BirthReport
)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role', 'house_number', 'is_staff', 'is_active')
    search_fields = ('username', 'email')
    list_filter = ('role', 'is_staff', 'is_active')
    ordering = ('username',)


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)


@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = ('name', 'region', 'created_at')
    search_fields = ('name', 'region__name')
    list_filter = ('region',)


@admin.register(Ward)
class WardAdmin(admin.ModelAdmin):
    list_display = ('name', 'district', 'created_at')
    search_fields = ('name', 'district__name')
    list_filter = ('district',)


@admin.register(Sheha)
class ShehaAdmin(admin.ModelAdmin):
    list_display = ('user', 'ward', 'created_at')
    search_fields = ('user__username', 'ward__name')
    list_filter = ('ward',)


@admin.register(Mother)
class MotherAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'nationality', 'marital_status', 'age', 'created_at')
    search_fields = ('first_name', 'last_name')
    list_filter = ('nationality', 'marital_status')


@admin.register(Father)
class FatherAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'nationality', 'age', 'created_at')
    search_fields = ('first_name', 'last_name')
    list_filter = ('nationality',)


@admin.register(Child)
class ChildAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'gender', 'birth_type', 'birth_status', 'date_of_birth', 'created_at')
    search_fields = ('first_name', 'last_name')
    list_filter = ('gender', 'birth_type', 'birth_status')


@admin.register(BirthReport)
class BirthReportAdmin(admin.ModelAdmin):
    list_display = ('child', 'mother', 'father', 'reporter', 'reporter_relation', 'date', 'created_at')
    search_fields = (
        'child__first_name', 'child__last_name',
        'mother__first_name', 'mother__last_name',
        'father__first_name', 'father__last_name',
        'reporter__username',
    )
    list_filter = ('reporter_relation', 'date')
