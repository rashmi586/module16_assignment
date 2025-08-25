from django.contrib import admin
from .models import User,Student,Item

# Register your models here.
admin.site.site_header = "My Custom Admin"
admin.site.site_title = "My Admin Portal"
admin.site.index_title = "Welcome to My Admin Dashboard"

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_dispaly=('id','name','email','password')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_dispaly=('name','age','grade','email')
    search_fields = ('name', 'email') # Enable search by name and email
    list_filter = ('age'), # Filters for easier navigation

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_dispaly=('id','name','description')

