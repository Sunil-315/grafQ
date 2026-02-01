import os
from supabase import create_client, Client
from django.conf import settings


class SupabaseStorage:
    """Helper class for uploading files to Supabase Storage"""
    
    def __init__(self):
        self.client: Client = create_client(
            settings.SUPABASE_URL,
            settings.SUPABASE_KEY
        )
        self.bucket = settings.SUPABASE_BUCKET
    
    def upload_file(self, file, folder: str, filename: str = None) -> str:
        """
        Upload a file to Supabase Storage
        
        Args:
            file: Django UploadedFile object
            folder: Folder path in the bucket (e.g., 'thumbnails', 'previews', 'full_books')
            filename: Optional custom filename (uses original if not provided)
        
        Returns:
            Public URL of the uploaded file
        """
        if filename is None:
            filename = file.name
        
        # Create full path
        file_path = f"{folder}/{filename}"
        
        # Upload file
        self.client.storage.from_(self.bucket).upload(
            file_path,
            file.read(),
            file_options={"content-type": file.content_type}
        )
        
        # Get public URL
        public_url = self.client.storage.from_(self.bucket).get_public_url(file_path)
        return public_url
    
    def delete_file(self, file_url: str):
        """Delete a file from Supabase Storage given its public URL"""
        # Extract file path from URL
        file_path = file_url.split(f'{self.bucket}/')[-1]
        self.client.storage.from_(self.bucket).remove([file_path])
