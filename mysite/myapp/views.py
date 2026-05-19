from django.shortcuts import get_object_or_404, render, redirect
from .models import Food,Consume

def index(request):
    if request.method=="POST" and request.user.is_authenticated:
        consumed_food_id = request.POST['food']
        food = Food.objects.get(id=consumed_food_id)
        
        user = request.user
        consume = Consume(user=user,food_consumed=food)
        consume.save()

    foods = Food.objects.all()
    if request.user.is_authenticated:
        consumed_food = Consume.objects.filter(user=request.user)
    else:
        consumed_food = Consume.objects.none()

    return render(request,'myapp/modern-index.html',{'foods':foods,'consumed_food':consumed_food})

def delete_consume(request,id):
    if request.method=="POST" and request.user.is_authenticated:
        consumed_food = get_object_or_404(Consume, id=id, user=request.user)
        consumed_food.delete()
        return redirect("/")
    return render(request,'myapp/delete.html')
