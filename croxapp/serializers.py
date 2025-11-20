from rest_framework import serializers
from .models import HeroSection,SubCategory,Category,Video,NewsPost,GameMode

class HeroSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = HeroSection
        fields = '__all__'

class SubCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = '__all__'


class CategorySerializer(serializers.ModelSerializer):
    subcategories = SubCategorySerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'subcategories']


class GameModeSerializer(serializers.ModelSerializer):
    class Meta:
        model = GameMode
        fields = ['id', 'name', 'slug']


class VideoSerializer(serializers.ModelSerializer):
    youtube_embed_url = serializers.ReadOnlyField()
    category_name = serializers.CharField(source='category.name', read_only=True)
    category_id = serializers.IntegerField(source='category.id', read_only=True)
    subcategory_name = serializers.CharField(source='subcategory.name', read_only=True)
    gamemode_name = serializers.CharField(source='gamemode.name', read_only=True)
    gamemode_slug = serializers.CharField(source='gamemode.slug', read_only=True)

    class Meta:
        model = Video
        fields = [
            'id', 'title', 'youtube_url', 'description',
            'category_name', 'category_id', 'subcategory_name','youtube_embed_url','gamemode_name', 'gamemode_slug',
        ]



class NewsPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsPost
        fields = '__all__'