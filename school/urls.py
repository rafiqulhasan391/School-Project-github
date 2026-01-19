"""
URL configuration for school project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from members.views import home 
from members.views import base
from members.views import abc
from members.views import member
from django.views.generic import TemplateView
from members.views import MemberListView, MemberDetailView,MemberCreateView,MemberUpdateView,MemberDeleteView
from notices.views import NoticeListView,NoticeDetailView,NoticeCreateView,NoticeUpdateView,NoticeDeleteView
from notices.views import Notice
from routine.views import RoutineListView,RoutineDetailView,RoutineCreateView,RoutineUpdateView,RoutineDeleteView
from routine.views import Routine



urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('base/', base, name='base'),
    path('abc/', abc, name='abc'),
    path('members/', MemberListView.as_view(),name= 'members'),
    path('members/<int:pk>',MemberDetailView.as_view(),name= 'member_detail'),
    path('member/create/',MemberCreateView.as_view(),name ='member_create'),
    path('member/<int:pk>/',MemberUpdateView.as_view(),name='member_update'),
    path('member/<int:pk>/delete/',MemberDeleteView.as_view(),name='member_delete'),
    path('notices/', NoticeListView.as_view(),name= 'notices'),
    path('notices/create/',NoticeCreateView.as_view(),name='notice_create'),
    path('notices/<int:pk>/update/',NoticeUpdateView.as_view(),name = 'notice_update'),
    path('notices/<int:pk>/', NoticeDetailView.as_view(),name= 'notice_detail'),
    path('notices/<int:pk>/delete',NoticeDeleteView.as_view(),name = 'notice_delete'),
    path('routine/',RoutineListView.as_view(),name = 'routine'),
    path('routine/<int:pk>',RoutineDetailView.as_view(),name= 'routine_detail'),
    path('routine/create/',RoutineCreateView.as_view(),name ='routine_create'),
    path('routine/<int:pk>/',RoutineUpdateView.as_view(),name='routine_update'),
    path('routine/<int:pk>/delete/',RoutineDeleteView.as_view(),name='routine_delete'),

]




if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)