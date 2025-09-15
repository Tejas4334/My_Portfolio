from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

app_name = 'Portfolio'

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_project, name='add_project'),
    path('project/<int:pk>/', views.project_detail, name='project_detail'),
    path('project/<int:pk>/contact/', views.contact_creator, name='contact_creator'),
    path('my-projects/',views.my_projects,name='my_projects'),
    path('my_project/<int:pk>/', views.my_project_detail, name='my_project_detail'),
    path('project/<int:pk>/edit_project.html/', views.edit_project, name='edit_project'),
    path('project/<int:pk>/delete/', views.delete_project, name='delete_project'),
    
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)