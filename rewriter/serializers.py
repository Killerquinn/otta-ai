from rest_framework import serializers
from .models import Style, Rewrite

class StyleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Style
        fields = ('slug', 'name')

class RewriteSerializer(serializers.ModelSerializer):
    style = serializers.SlugRelatedField(
        slug_field='slug',
        queryset=Style.objects.filter(is_active=True),
    )

    class Meta:
        model = Rewrite
        fields = ('id', 'user_id', 'style', "original_text", "result_text", "created_at")
        read_only_fields = ('result_text',)
