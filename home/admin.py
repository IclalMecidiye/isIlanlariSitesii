from django.contrib import admin

from home.models import Setting


class SettingAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'status', 'update_at']
    list_filter = ['status']
    readonly_fields = ('create_at', 'update_at')
    fieldsets = (
        ('Genel Bilgiler', {
            'fields': ('title', 'keywords', 'description', 'company', 'icon', 'status'),
        }),
        ('İletişim Bilgileri', {
            'fields': ('address', 'phone', 'fax', 'email', 'contact'),
        }),
        ('SMTP Ayarları', {
            'fields': ('smtp_server', 'smtp_email', 'smtp_password', 'smtp_port'),
            'classes': ('collapse',),
            'description': 'E-posta gönderimi için SMTP yapılandırması',
        }),
        ('Sosyal Medya', {
            'fields': ('facebook', 'instagram', 'twitter'),
            'classes': ('collapse',),
        }),
        ('İçerik', {
            'fields': ('aboutus', 'references'),
        }),
        ('Tarihler', {
            'fields': ('create_at', 'update_at'),
            'classes': ('collapse',),
        }),
    )


admin.site.register(Setting, SettingAdmin)
