from django.contrib import admin
from .models import KBEntry, Company, QueryLog

admin.site.register(KBEntry)
admin.site.register(Company)
admin.site.register(QueryLog)