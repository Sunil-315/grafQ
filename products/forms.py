from django import forms
from .models import EBook
from .storage import SupabaseStorage
import uuid


class EBookAdminForm(forms.ModelForm):
    """Custom form for uploading EBook files to Supabase"""
    
    thumbnail_upload = forms.ImageField(
        required=False,
        help_text="Upload thumbnail image (will be stored in Supabase)"
    )
    preview_file_upload = forms.FileField(
        required=False,
        help_text="Upload preview PDF (will be stored in Supabase)"
    )
    full_file_upload = forms.FileField(
        required=False,
        help_text="Upload full PDF (will be stored in Supabase)"
    )
    
    class Meta:
        model = EBook
        fields = '__all__'
    
    def save(self, commit=True):
        instance = super().save(commit=False)
        storage = SupabaseStorage()
        
        # Generate unique filename prefix using book title
        file_prefix = f"{uuid.uuid4().hex[:8]}_{instance.title.replace(' ', '_')}"
        
        # Handle thumbnail upload
        if self.cleaned_data.get('thumbnail_upload'):
            thumbnail_file = self.cleaned_data['thumbnail_upload']
            filename = f"{file_prefix}_thumbnail.{thumbnail_file.name.split('.')[-1]}"
            instance.thumbnail = storage.upload_file(thumbnail_file, 'thumbnails', filename)
        
        # Handle preview file upload
        if self.cleaned_data.get('preview_file_upload'):
            preview_file = self.cleaned_data['preview_file_upload']
            filename = f"{file_prefix}_preview.pdf"
            instance.preview_file = storage.upload_file(preview_file, 'previews', filename)
        
        # Handle full file upload
        if self.cleaned_data.get('full_file_upload'):
            full_file = self.cleaned_data['full_file_upload']
            filename = f"{file_prefix}_full.pdf"
            instance.full_file = storage.upload_file(full_file, 'full_books', filename)
        
        if commit:
            instance.save()
        
        return instance
