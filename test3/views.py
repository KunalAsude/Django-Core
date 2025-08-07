from django.shortcuts import render

def test3_file(req):
    return render(req,'test3/index.html')


def second(req):
    files = 10
    no={'no':'Third','name':'Presentation','files':files}
    return render(req,'test3/django.html',no)