from django.contrib import admin
from .models import Student, Bill, Payment

admin.site.register(Student)
admin.site.register(Bill)
admin.site.register(Payment)