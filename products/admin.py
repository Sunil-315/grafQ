from django.contrib import admin
from .models import EBook, Purchase
from .forms import EBookAdminForm


@admin.register(EBook)
class EBookAdmin(admin.ModelAdmin):
    form = EBookAdminForm
    list_display = ['title', 'author', 'price', 'created_at']
    list_filter = ['created_at', 'author']
    search_fields = ['title', 'author']
    readonly_fields = ['created_at', 'updated_at', 'thumbnail', 'preview_file', 'full_file']
    fieldsets = (
        ('Book Information', {
            'fields': ('title', 'author', 'price')
        }),
        ('File Uploads', {
            'fields': ('thumbnail_upload', 'preview_file_upload', 'full_file_upload'),
            'description': 'Upload files here. They will be automatically uploaded to Supabase.'
        }),
        ('Supabase URLs (Auto-generated)', {
            'fields': ('thumbnail', 'preview_file', 'full_file'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ['user', 'ebook', 'is_paid', 'purchased_at']
    list_filter = ['is_paid', 'purchased_at']
    search_fields = ['user__username', 'user__email', 'ebook__title', 'stripe_session']
    readonly_fields = ['purchased_at']
    fieldsets = (
        ('Purchase Details', {
            'fields': ('user', 'ebook')
        }),
        ('Payment Information', {
            'fields': ('stripe_session', 'is_paid')
        }),
        ('Timestamps', {
            'fields': ('purchased_at',),
            'classes': ('collapse',)
        }),
    )
