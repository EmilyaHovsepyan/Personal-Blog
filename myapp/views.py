from django.shortcuts import render
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import redirect, get_object_or_404
from .models import articles
import json
from datetime import datetime, date

def loginpage(request):

    if request.method == 'POST':
        # print(request.POST.get)
        username = request.POST.get('username')
        password = request.POST.get('password')

        print(username, password)

        user = authenticate(request, username=username, password=password)

        if user:
            print(user)
            login(request, user)
            if user.is_superuser:
                return redirect('superuser')
            else:
                return redirect('regularuser')
            
    return render(request, 'login.html')

@login_required
def regular(request):
    # data = list(articles.objects.values('id', 'title', 'date'))
    data = articles.objects.all()
    res = []
    for i in data:
        res.append([i.id,i.title, str(i.date)])

    print(json.dumps(res))
    res = json.dumps(res)
    return render(request, 'regular.html', {'data':res})


def articleshow(request, id):
    print('hi kuku')
    article = articles.objects.get(id = id)
    
    listik = {
        'title' : article.title,
        'date' : article.date.strftime('%Y-%m-%d'),
        'text' : article.story
    }
    print(json.dumps(listik))

    return render(request, 'articlshow.html', {'info':json.dumps(listik)})


@login_required
def super(request):

    data = articles.objects.all()
    res = []
    for i in data:
        res.append([i.id,i.title])
    
    res = json.dumps(res)
    return render(request, 'super.html', {'data':res})


def edit(request, id):

    print(id)
    data = articles.objects.get(id = id)

    data = {
        'id':data.id,
        'title':data.title,
        'data':data.date.strftime('%Y-%m-%d'),
        'text':data.story
    }
    return render(request, 'edit.html', {'data':json.dumps(data)})


def ajaxfetch(request):
    if request.method == 'POST':
        data = json.loads(request.body)

        title = data['title']
        content = data['content']
        id = data['id']


        obj = articles.objects.filter(id=id).update(title=title, story=content, date=str(date.today()))


        return JsonResponse({'success':True})

def ajaxdelete(request):
    if request.method == 'POST':

        data = json.loads(request.body)
        print(data)
        articles.objects.filter(id=data['id']).delete()

        return JsonResponse({'success':True})


def new(request):

    datee = str(date.today())
    return render(request, 'new.html', {'date':json.dumps(datee)})


def ajaxnew(request):
    if request.method == 'POST':

        data = json.loads(request.body)
        print('fffff')


        kuku = datetime.strptime(data['date'], '%Y-%m-%d')
        articles.objects.create(title = data['title'], date=data['date'], story=data['content'])
        return JsonResponse({'success':True})