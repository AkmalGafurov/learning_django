from django.shortcuts import render
from django.http import HttpResponse,JsonResponse



def home(response):
    return HttpResponse('Hello from home page')


def about(request):
    data = {
        'data':{
            'status_code':200,
            'message':'Hello from about page'
        }
    }
    return JsonResponse(data)


def name_view(request,name):
    return HttpResponse(f"Hello  from {name}")


def age_view(request,age):
    if age > 18:
        return HttpResponse(f' Sizning yoshingiz {age} da. Siz voyaga yetgan hisoblanasz va bizning saytimizdan foydalana olasz ')
    else:
        return HttpResponse(f' Sizning yoshingiz {age} voyaga yetmagansz shuning uchun bizning saytimizdan foydalana olmaysz')


def my_location(request,location):
    if location == 'Tashkent':
        return HttpResponse(f"Uzbekistonning {location} viloyatida faoliyat yuritasz")
    elif location == 'Fergana':
        return HttpResponse(f"Uzbekistonning {location} viloyatida faoliyat yuritasz")
    elif location == 'Andijon':
        return HttpResponse(f"Uzbekistonning {location} viloyatida faoliyat yuritasz")
    elif location == 'Namangan':
        return HttpResponse(f"Uzbekistonning {location} viloyatida faoliyat yuritasz")
    elif location == 'Sirdaryo':
        return HttpResponse(f"Uzbekistonning {location} viloyatida faoliyat yuritasz")
    elif location == 'Jizzax':
        return HttpResponse(f"Uzbekistonning {location} viloyatida faoliyat yuritasz")
    elif location == 'Samarqand':
        return HttpResponse(f"Uzbekistonning {location} viloyatida faoliyat yuritasz")
    elif location == 'Navoiy':
        return HttpResponse(f"Uzbekistonning {location} viloyatida faoliyat yuritasz")
    elif location == 'Surxondaryo':
        return HttpResponse(f"Uzbekistonning {location} viloyatida faoliyat yuritasz")
    elif location == 'Buxaro':
        return HttpResponse(f"Uzbekistonning {location} viloyatida faoliyat yuritasz")
    elif location == 'Qashqadaryo':
        return HttpResponse(f"Uzbekistonning {location} viloyatida faoliyat yuritasz")
    elif location == 'Xorazm':
        return HttpResponse(f"Uzbekistonning {location} viloyatida faoliyat yuritasz")
    elif location == 'Qoraqalpogiston':
        return HttpResponse(f"Uzbekistonning {location} viloyatida faoliyat yuritasz")
    else:
        return HttpResponse(f"Siz Uzbekiston hududida emassz va bu saytimizdan foydalana olmaysiz !")