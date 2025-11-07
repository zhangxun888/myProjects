from django.urls import path
from . import views

app_name='myapp'
urlpatterns=[
    path(r'',views.index,name='index'),
    path(r'detail/<int:page>/',views.detail,name='detail_page'),
    path(r'monitoring/',views.monitor,name='monitor_page'),
    # 测试页面
    path(r'test/',views.test,name='test'),
    # 数据导入页面
    path(r'import/',views.import_data,name='import_data'),
    # 表格数据页面
    path(r'table/',views.table_data,name='table_data'),

]