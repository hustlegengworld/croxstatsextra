from django.urls import path
from . import views

urlpatterns = [
    path('hero/', views.get_active_hero, name='get_active_hero'),
    path('categories/', views.get_categories, name='get_categories'),
    path('categories/<slug:slug>/subcategories/', views.get_subcategories_by_category, name='get_subcategories_by_category'),
    path('videos/', views.get_all_videos, name='get_all_videos'),
    path('videos/random/', views.get_random_videos, name='get_random_videos'),
    path('videos/<int:pk>/', views.get_single_video, name='get_single_video'),
    path('news/', views.get_news_posts, name='get_news_posts'),
    path("videos/category/<int:category_id>/related/", views.related_videos, name="related-videos"),
    path('gamemodes/', views.game_mode_list, name='gamemode-list'),
    path('videos/ps5/', views.ps5_videos, name='ps5-video-list'),
    path('videos/ps4/', views.ps4_videos, name='ps4-videos'),
    path('videos/ps3/', views.ps3_videos, name='ps3-videos'),
    path('videos/ps2/', views.ps2_videos, name='ps2-videos'),
    path('videos/W11-08/', views.w11_videos, name='W11-08-videos'),
    path('videos/XBOX/', views.XBOX_videos, name='XBOX-videos'),
    path('videos/talkshow/', views.talkshow_videos, name='talkshow-videos'),
    path('videos/cornertalk/', views.cornertalk_videos, name='cornertalk-videos'),
    path('videos/croxstats-league/', views.croxleague_videos, name='croxleague_videos'),
    path('videos/croxstats-cup/', views.croxcup_videos, name='croxcup_videos'),
    path("videos/random/podcast-highlights/", views.random_podcast_highlight_videos),
    path("videos/random/croxtra-events-videos/", views.random_croxtra_events_videos),
    path("videos/country-football-highlights-videos/", views.country_football_highlights_videos),
    path("videos/club-football-highlights-videos/", views.club_football_highlights_videos),



]