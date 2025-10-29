from django.shortcuts import render, redirect
from .cat import Cat

def home(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        if name:
            cat = Cat(name=name)
            request.session['cat_data'] = cat.to_dict()
            return redirect('cat_info')
    return render(request, 'home.html')

def cat_info(request):
    if 'cat_data' not in request.session:
        return redirect('home')

    cat = Cat.from_dict(request.session['cat_data'])

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'feed':
            cat.feed()
        elif action == 'play':
            cat.play()
        elif action == 'sleep':
            cat.sleep()
        request.session['cat_data'] = cat.to_dict()

    avatar = cat.get_avatar()

    return render(request, 'cat_info.html', {'cat': cat, 'avatar': avatar})
