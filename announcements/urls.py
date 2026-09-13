from django.urls import path

from .views import AnnouncementDetailsView,AnnouncementListCreateView

urlpatterns=[
    path("announcement/",AnnouncementListCreateView.as_view(),name="Announcement-list-created"),
    path("announcement/<int:id>",AnnouncementDetailsView.as_view(),name="Announcement-details")
]