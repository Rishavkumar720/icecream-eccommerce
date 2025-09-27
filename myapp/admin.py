from django.contrib import admin
from .models import Contact  
from django.contrib import admin
from .models import IceCream

admin.site.register(IceCream)


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'message', 'date')
