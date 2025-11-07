from django.views.decorators.cache import cache_page
from django.shortcuts import render
from.models import zhilian
from .db import *

import json


@cache_page(24*3600)
def index(request):
    data=index_data()

    # 地图数据
    map_data=data[0]

    # 右侧上部柱状图数据
    ringt_top_data=data[1]

    # 右侧下部数据
    right_bottom_data=data[2]

    return render(request, 'myapp/index.html',context={
        'map_data':map_data,
        'ringt_top_data':ringt_top_data,
        'right_bottom_data':right_bottom_data,
    })

@cache_page(24*3600)
def detail(request,page):
    '''
    详情页视图函数
    :param request:
    :return:
    '''

    # 筛选地图数据
    mapData=get_map_data(page)

    # 各城市职位排名
    rightTop=top100_city_data(page)

    # 各城市职位数所占比重
    rightBottom=to5LevelCityPie(page)

    # 词云
    wordCloudData=wordCloud(page)

    # Top5职位柱状图
    top5JobNum=getTop5JobNum(page)

    # 工作年限与薪资
    salary_exp=exp_salary(page)

    # 学历与薪资
    salary_level=level_salary(page)


    return render(request,'myapp/detail_page.html',{
        'map_data':mapData,
        'right_top':rightTop,
        'right_bottom':rightBottom,
        'word_cloud_data':wordCloudData,
        'top5JobNum':top5JobNum,
        'salary_exp':salary_exp,
        'salary_level':salary_level
    })


def monitor(request):
    data=crawl_monitor_page()
    context={"jobData":data}
    return render(request,"myapp/monitor_page.html",context)


def test(request):
    keys=list()
    with open('./myapp/static/myapp/keywords.json','r',encoding='utf-8') as f:
        keys=json.loads(f.read())
    sum = 0
    for key in keys[0]['Job_keywords']:
        result = zhilian.objects(jobType__icontains=key).count()
        sum += result

    job_data_all = zhilian.objects.values_list('city')
    data=job_data_all.count()

    return render(request,'myapp/test.html')

def import_data(request):
    """
    从MongoDB导入数据到SQLite视图函数
    :param request:
    :return:
    """
    from .models import MySQLJob
    import time

    start_time = time.time()
    imported_count = 0

    # 从MongoDB获取所有数据
    mongo_data = zhilian.objects.all()

    # 批量导入到SQLite
    for item in mongo_data:
        # 创建SQLite记录
        mysql_job = MySQLJob(
            jobType=item.jobType,
            jobName=item.jobName,
            emplType=item.emplType,
            eduLevel=item.eduLevel,
            companyName=item.companyName,
            salary=str(item.salary),
            welfare=str(item.welfare),
            city=item.city,
            workingExp=str(item.workingExp),
            infoComLink=item.infoComLink,
            positionUrl=item.positionUrl,
            extractSkillTag=str(item.extractSkillTag),
            releaseTime=item.releaseTime
        )
        mysql_job.save()
        imported_count += 1

    end_time = time.time()
    import_time = round(end_time - start_time, 2)

    return render(request, 'myapp/import_status.html', {
        'imported_count': imported_count,
        'import_time': import_time
    })

def table_data(request):
    """
    表格数据展示视图函数
    :param request:
    :return:
    """
    from django.core.paginator import Paginator
    import pandas as pd
    from django.http import HttpResponse
    import io
    from .models import MySQLJob

    # 获取所有职位数据
    job_data = MySQLJob.objects.all()

    # 分页处理
    paginator = Paginator(job_data, 20)  # 每页20条数据
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # 下载功能处理
    if request.GET.get('download'):
        # 将数据转换为DataFrame
        data_list = []
        for job in job_data:
            data_list.append({
                'jobType': job.jobType,
                'jobName': job.jobName,
                'emplType': job.emplType,
                'eduLevel': job.eduLevel,
                'companyName': job.companyName,
                'salary': job.salary,
                'welfare': job.welfare,
                'city': job.city,
                'workingExp': job.workingExp,
                'infoComLink': job.infoComLink,
                'positionUrl': job.positionUrl,
                'extractSkillTag': job.extractSkillTag,
                'releaseTime': job.releaseTime
            })
        df = pd.DataFrame(data_list)

        # 导出为CSV或Excel
        file_format = request.GET.get('format', 'csv')
        if file_format == 'csv':
            response = HttpResponse(content_type='text/csv')
            response['Content-Disposition'] = 'attachment; filename="job_data.csv"'
            df.to_csv(path_or_buf=response, index=False, encoding='utf-8-sig')
            return response
        elif file_format == 'excel':
            response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
            response['Content-Disposition'] = 'attachment; filename="job_data.xlsx"'
            df.to_excel(excel_writer=response, index=False, engine='openpyxl')
            return response

    return render(request, 'myapp/table_data.html', {'page_obj': page_obj})

