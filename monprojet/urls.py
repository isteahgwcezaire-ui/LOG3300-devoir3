from django.contrib import admin
from django.urls import path, include
from django.contrib.auth.views import LogoutView


class CustomLogoutView(LogoutView):
    http_method_names = ['get', 'post']

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/logout/', CustomLogoutView.as_view(), name='logout'),
    path('', include('app.urls')),   # 👈 lien vers ton app
    path('accounts/', include('django.contrib.auth.urls')),
]