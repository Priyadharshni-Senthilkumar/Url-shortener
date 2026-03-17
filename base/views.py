import random
import string
from django.shortcuts import render, redirect,get_object_or_404
from .models import Url

def index(request):

    short_url = None

    if request.method == "POST":

        link = request.POST.get('link')

        code = ''.join(random.choice(string.ascii_letters) for i in range(6))

        Url.objects.create(link=link, uuid=code)

        short_url = request.build_absolute_uri(code+'/')

    return render(request,'index.html',{'short_url':short_url})

def go(request,code):
    url =get_object_or_404(Url, uuid=code)
    return redirect(url.link)


'''
https://www.google.com/search?q=adventure+images&sca_esv=df3bf9aa0d357044&sxsrf=ANbL-n5n8NSTO1woK5I2eTrlkCGeGdoGsw%3A1773773004150&ei=zKC5acbuCICUseMPj6rmkAw&biw=767&bih=730&udm=2&oq=adventure&gs_lp=Egxnd3Mtd2l6LXNlcnAiCWFkdmVudHVyZSoCCAAyChAjGPAFGMkCGCcyChAjGPAFGMkCGCcyDRAAGIAEGIoFGEMYsQMyChAAGIAEGIoFGEMyChAAGIAEGBQYhwIyDRAuGIAEGIoFGEMYsQMyChAuGIAEGIoFGEMyBRAAGIAEMggQABiABBixAzIIEAAYgAQYsQNI6C9QkwVYiSJwAngBkAECmAFnoAHNCaoBBDEzLjG4AQHIAQD4AQGYAgygAtAHqAIKwgIKEAAYRxjWBBiwA8ICDRAAGIAEGIoFGEMYsAPCAgQQIxgnwgIOEAAYgAQYigUYkQIYsQPCAg0QABiABBgUGIcCGLEDwgILEAAYgAQYsQMYgwHCAgcQIxjqAhgnwgIWEC4YgAQYigUYQxixAxiDARjHARjRA8ICDhAAGIAEGIoFGLEDGIMBwgIKECMYyQIY8AUYJ8ICEBAAGIAEGIoFGEMYsQMYgwGYAw3xBUGzw75bIobciAYBkAYKkgcEMTAuMqAHnHeyBwM4LjK4B70HwgcGMi0xMS4xyAdJgAgB&sclient=gws-wiz-serp

http://127.0.0.1:8000/sajxGY/

'''
