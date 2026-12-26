from django.db import models

# Create your models here.

class Style(models.Model):
    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=100)
    prompt = models.TextField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Rewrite(models.Model):
    user_id = models.UUIDField(db_index=True)
    style = models.ForeignKey(Style, on_delete=models.PROTECT)
    original_text = models.TextField()
    result_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.style} for {self.user_id}'
