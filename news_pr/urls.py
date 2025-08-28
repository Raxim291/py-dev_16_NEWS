from django.contrib import admin
from django.urls import path
from news_app.views import homepage,detail,regis,log_in,log_out

from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    path('admin/', admin.site.urls),
    path('news/',homepage,name='home'),
    path('detail/<int:id>/',detail,name='detail'),
    path('registration/',regis,name='regis'),
    path('logout/',log_out,name='logout'),
    path('login/',log_in,name='login'),
    



]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)













































































