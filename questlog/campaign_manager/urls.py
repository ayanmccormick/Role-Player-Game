"""
URL patterns for the campaign_manager app.

These are included from questlog/urls.py, so the paths here are relative
to the root of the site (no prefix is added).

URL naming conventions used here:
  - Named URLs (name='...') let templates use {% url 'name' %} instead of
    hardcoding paths. This means URL changes only need to happen in one place.
"""

from django.urls import path
from . import views

urlpatterns = [

    # ── Dashboard ──────────────────────────────────────────────────
    path('', views.dashboard, name='dashboard'),


    # ── Campaigns ──────────────────────────────────────────────────
    path('campaigns/', views.campaign_list, name='campaign_list'),
    path('campaigns/create/', views.campaign_create, name='campaign_create'),
    path('campaigns/<int:pk>/', views.campaign_detail, name='campaign_detail'),
    path('campaigns/<int:pk>/edit/', views.campaign_edit, name='campaign_edit'),
    path('campaigns/<int:pk>/join/', views.campaign_join, name='campaign_join'),


    # ── Locations (nested under campaign) ─────────────────────────
    path(
        'campaigns/<int:campaign_pk>/locations/create/',
        views.location_create,
        name='location_create',
    ),
    path('locations/<int:pk>/', views.location_detail, name='location_detail'),


    # ── NPCs (nested under campaign) ───────────────────────────────
    path(
        'campaigns/<int:campaign_pk>/npcs/create/',
        views.npc_create,
        name='npc_create',
    ),
    path('npcs/<int:pk>/', views.npc_detail, name='npc_detail'),


    # ── Quests (nested under campaign) ─────────────────────────────
    path(
        'campaigns/<int:campaign_pk>/quests/create/',
        views.quest_create,
        name='quest_create',
    ),
    path('quests/<int:pk>/', views.quest_detail, name='quest_detail'),
    path('quests/<int:pk>/edit/', views.quest_edit, name='quest_edit'),
    path(
        'quests/<int:quest_pk>/assign-character/',
        views.assign_character_to_quest,
        name='assign_character_to_quest',
    ),


    # ── Sessions (nested under campaign) ───────────────────────────
    path(
        'campaigns/<int:campaign_pk>/sessions/create/',
        views.session_create,
        name='session_create',
    ),
    path('sessions/<int:pk>/', views.session_detail, name='session_detail'),


    # ── Encounters (nested under session) ──────────────────────────
    path(
        'sessions/<int:session_pk>/encounters/create/',
        views.encounter_create,
        name='encounter_create',
    ),


    # ── Characters (nested under campaign) ─────────────────────────
    path(
        'campaigns/<int:campaign_pk>/characters/create/',
        views.character_create,
        name='character_create',
    ),
    path('characters/<int:pk>/', views.character_detail, name='character_detail'),
    path('characters/<int:pk>/edit/', views.character_edit, name='character_edit'),


    # ── Inventory ──────────────────────────────────────────────────
    path(
        'characters/<int:character_pk>/inventory/add/',
        views.add_item_to_character,
        name='add_item_to_character',
    ),
]