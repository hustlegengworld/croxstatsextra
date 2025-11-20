from rest_framework.decorators import api_view
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
import random
from .models import HeroSection,Category, SubCategory,Video,NewsPost,GameMode
from .serializers import HeroSectionSerializer,CategorySerializer, SubCategorySerializer,VideoSerializer,NewsPostSerializer,GameModeSerializer
from rest_framework import status
from django.db.models import Q


@api_view(['GET'])
@permission_classes([AllowAny])
def get_active_hero(request):
    hero = HeroSection.objects.filter(is_active=True).first()
    if not hero:
        return Response({"message": "No active hero found."}, status=404)

    serializer = HeroSectionSerializer(hero)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_categories(request):
    """
    List all categories (with subcategories included).
    """
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_subcategories_by_category(request, slug):
    """
    Get all subcategories under a given category slug.
    """
    try:
        category = Category.objects.get(slug=slug)
    except Category.DoesNotExist:
        return Response({"error": "Category not found."}, status=404)

    subcategories = category.subcategories.all()
    serializer = SubCategorySerializer(subcategories, many=True)
    return Response(serializer.data)



@api_view(['GET'])
@permission_classes([AllowAny])
def get_all_videos(request):
    """
    List all videos or filter by category/subcategory.
    Example:
    /api/videos/?category=competitions
    /api/videos/?subcategory=croxstats-league
    """
    category_slug = request.GET.get('category')
    subcategory_slug = request.GET.get('subcategory')

    videos = Video.objects.all()

    if category_slug:
        videos = videos.filter(category__slug=category_slug)
    if subcategory_slug:
        videos = videos.filter(subcategory__slug=subcategory_slug)

    serializer = VideoSerializer(videos, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_random_videos(request):
    """
    Return 10 random videos across all categories.
    """
    all_videos = list(Video.objects.all())
    random.shuffle(all_videos)
    random_videos = all_videos[:10]
    serializer = VideoSerializer(random_videos, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_single_video(request, pk):
    """
    Get single video details and related videos.
    """
    try:
        video = Video.objects.get(pk=pk)
    except Video.DoesNotExist:
        return Response({"error": "Video not found."}, status=404)

    serializer = VideoSerializer(video)
    data = serializer.data

    # Get 5 related videos from same category
    related = Video.objects.filter(category=video.category).exclude(id=video.id)[:5]
    related_serializer = VideoSerializer(related, many=True)

    return Response({
        "video": data,
        "related_videos": related_serializer.data
    })


@api_view(['GET'])
@permission_classes([AllowAny])
def get_news_posts(request):
    """
    Get all active news posts.
    """
    news = NewsPost.objects.filter(is_active=True)
    serializer = NewsPostSerializer(news, many=True)
    return Response(serializer.data)


@api_view(["GET"])
@permission_classes([AllowAny])
def related_videos(request, category_id):
    videos = Video.objects.filter(category_id=category_id)
    count = videos.count()

    if count == 0:
        return Response({"detail": "No videos found for this category."}, status=status.HTTP_404_NOT_FOUND)

    # Pick up to 5 random videos
    random_videos = random.sample(list(videos), min(count, 5))
    serializer = VideoSerializer(random_videos, many=True)
    return Response(serializer.data)


# 🔹 Get all game modes
@api_view(['GET'])
@permission_classes([AllowAny])
def game_mode_list(request):
    modes = GameMode.objects.all().order_by('name')
    serializer = GameModeSerializer(modes, many=True)
    return Response(serializer.data)


# 🔹 Get all PS5 videos (optionally filtered by game mode)
@api_view(['GET'])
@permission_classes([AllowAny])
def ps5_videos(request):
    gamemode_slug = request.GET.get('gamemode')
    queryset = Video.objects.filter(subcategory__name__iexact='PS5')

    if gamemode_slug:
        queryset = queryset.filter(gamemode__slug=gamemode_slug)

    serializer = VideoSerializer(queryset, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([AllowAny])
def ps4_videos(request):
    gamemode_slug = request.GET.get('gamemode')
    videos = Video.objects.filter(subcategory__name__iexact='PS4')

    if gamemode_slug:
        videos = videos.filter(gamemode__slug=gamemode_slug)

    serializer = VideoSerializer(videos, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def ps3_videos(request):
    gamemode_slug = request.GET.get('gamemode')
    videos = Video.objects.filter(subcategory__name__iexact='PS3')

    if gamemode_slug:
        videos = videos.filter(gamemode__slug=gamemode_slug)

    serializer = VideoSerializer(videos, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def ps2_videos(request):
    gamemode_slug = request.GET.get('gamemode')
    videos = Video.objects.filter(subcategory__name__iexact='PS2')

    if gamemode_slug:
        videos = videos.filter(gamemode__slug=gamemode_slug)

    serializer = VideoSerializer(videos, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def w11_videos(request):
    gamemode_slug = request.GET.get('gamemode')
    videos = Video.objects.filter(subcategory__name__iexact='W11-08')

    if gamemode_slug:
        videos = videos.filter(gamemode__slug=gamemode_slug)

    serializer = VideoSerializer(videos, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def XBOX_videos(request):
    gamemode_slug = request.GET.get('gamemode')
    videos = Video.objects.filter(subcategory__name__iexact='XBOX')

    if gamemode_slug:
        videos = videos.filter(gamemode__slug=gamemode_slug)

    serializer = VideoSerializer(videos, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def talkshow_videos(request):
    gamemode_slug = request.GET.get('gamemode')
    videos = Video.objects.filter(subcategory__name__iexact='CROXSTATS-TALK-SHOW')

    if gamemode_slug:
        videos = videos.filter(gamemode__slug=gamemode_slug)

    serializer = VideoSerializer(videos, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def cornertalk_videos(request):
    gamemode_slug = request.GET.get('gamemode')
    videos = Video.objects.filter(subcategory__name__iexact='THE-CORNERZONE')

    if gamemode_slug:
        videos = videos.filter(gamemode__slug=gamemode_slug)

    serializer = VideoSerializer(videos, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def croxleague_videos(request):
    gamemode_slug = request.GET.get('gamemode')
    videos = Video.objects.filter(subcategory__name__iexact='CROXSTATS-LEAGUE')

    if gamemode_slug:
        videos = videos.filter(gamemode__slug=gamemode_slug)

    serializer = VideoSerializer(videos, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def croxcup_videos(request):
    gamemode_slug = request.GET.get('gamemode')
    videos = Video.objects.filter(subcategory__name__iexact='CROXSTATS-CUP')

    if gamemode_slug:
        videos = videos.filter(gamemode__slug=gamemode_slug)

    serializer = VideoSerializer(videos, many=True)
    return Response(serializer.data)


@api_view(["GET"])
@permission_classes([AllowAny])
def random_podcast_highlight_videos(request):
    try:
        categories = Category.objects.filter(
            Q(name__iexact="podcasts") | 
            Q(name__iexact="highlights")
        )

        # Fetch all subcategories under these two categories
        subcategory_ids = []
        for cat in categories:
            subcategory_ids.extend(cat.subcategories.values_list("id", flat=True))

        # Get videos from these subcategories
        videos = Video.objects.filter(category_id__in=subcategory_ids).order_by('?')[:20]

        serializer = VideoSerializer(videos, many=True)
        return Response(serializer.data)

    except Exception as e:
        return Response({"error": str(e)}, status=500)
    

@api_view(["GET"])
@permission_classes([AllowAny])
def random_croxtra_events_videos(request):
    try:
        categories = Category.objects.filter(
            Q(name__iexact="Competitions") | 
            Q(name__iexact="Y-GAMES")
        )

        # Fetch all subcategories under these two categories
        subcategory_ids = []
        for cat in categories:
            subcategory_ids.extend(cat.subcategories.values_list("id", flat=True))

        # Get videos from these subcategories
        videos = Video.objects.filter(category_id__in=subcategory_ids).order_by('?')[:20]

        serializer = VideoSerializer(videos, many=True)
        return Response(serializer.data)

    except Exception as e:
        return Response({"error": str(e)}, status=500)


@api_view(['GET'])
@permission_classes([AllowAny])
def club_football_highlights_videos(request):
    gamemode_slug = request.GET.get('gamemode')
    videos = Video.objects.filter(subcategory__name__iexact='CLUB-FOOTBALL-HIGHLIGHTS')

    if gamemode_slug:
        videos = videos.filter(gamemode__slug=gamemode_slug)

    serializer = VideoSerializer(videos, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def country_football_highlights_videos(request):
    gamemode_slug = request.GET.get('gamemode')
    videos = Video.objects.filter(subcategory__name__iexact='COUNTRY-FOOTBALL-HIGHLIGHTS')

    if gamemode_slug:
        videos = videos.filter(gamemode__slug=gamemode_slug)

    serializer = VideoSerializer(videos, many=True)
    return Response(serializer.data)