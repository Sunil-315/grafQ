from django.db import models
from django.contrib.auth import get_user_model

CustomUser = get_user_model()


class EBook(models.Model):
    """
    EBook model for ebooks on sale with downloadable PDFs and thumbnails powered by Supabase.
    """
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Price in USD")
    thumbnail = models.URLField(max_length=500, help_text="Supabase URL for ebook thumbnail")
    preview_file = models.URLField(max_length=500, help_text="Supabase URL for preview PDF")
    full_file = models.URLField(max_length=500, help_text="Supabase URL for full PDF")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} by {self.author}"


class Purchase(models.Model):
    """
    Purchase model to track which user bought which ebook via Stripe.
    """
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='purchases')
    ebook = models.ForeignKey(EBook, on_delete=models.CASCADE, related_name='purchases')
    stripe_session = models.CharField(max_length=255, unique=True, help_text="Stripe checkout session ID")
    is_paid = models.BooleanField(default=False)
    purchased_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-purchased_at']
        unique_together = ['user', 'ebook']

    def __str__(self):
        status = "Paid" if self.is_paid else "Pending"
        return f"{self.user.username} - {self.ebook.title} ({status})"
