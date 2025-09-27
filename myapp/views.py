from django.shortcuts import render,HttpResponse,redirect,get_object_or_404
from datetime import datetime 
from myapp.models import Contact,IceCream
from django.contrib import messages
from django.contrib.auth.decorators import login_required


def home(request):
    icecreams=IceCream.objects.all()

  
    return render (request,'index.html',{'icecreams':icecreams})
def aboutus(request):
  
    return render(request ,'about.html')
def services(request):
  
    return render (request,'services.html')
def contact(request):
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        message=request.POST.get('message')
        contact=Contact(name=name,email=email,phone=phone,message=message,date=datetime.today())
        contact.save()
        messages.success(request, "Query is uploaded we will reach you soon.")

  
    return render (request,'contact.html')


@login_required
def add_icecream(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        image = request.FILES.get('image')

        icecream = IceCream(name=name, description=description, price=price, image=image)
        icecream.save()
        messages.success(request, "Ice cream added successfully!")
        return redirect('home')

    return render(request, 'add_icecream.html')


def add_to_cart(request, icecream_id):
    icecream = get_object_or_404(IceCream, id=icecream_id)

    # Get cart from session or create one
    cart = request.session.get('cart', {})

    if str(icecream_id) in cart:
        cart[str(icecream_id)]['quantity'] += 1
    else:
        cart[str(icecream_id)] = {
            'name': icecream.name,
            'price': float(icecream.price),
            'quantity': 1
        }

    request.session['cart'] = cart
    messages.success(request, f"{icecream.name} added to cart.")
    return redirect('home')  # Redirect to homepage or icecream list


def view_cart(request):
    cart = request.session.get('cart', {})
    total = sum(item['price'] * item['quantity'] for item in cart.values())
    return render(request, 'cart.html', {'cart': cart, 'total': total})



def remove_from_cart(request, item_id):
    cart = request.session.get('cart', {})
    if item_id in cart:
        del cart[item_id]   # remove the item
        request.session['cart'] = cart
        messages.success(request, "Item removed from cart.")
    else:
        messages.warning(request, "Item not found in cart.")
    return redirect('view_cart')



def checkout(request):
    cart = request.session.get("cart", {})

    if not cart:
        messages.warning(request, "Your cart is empty.")
        return redirect("view_cart")

    request.session["cart"] = {}
    request.session.modified = True

    messages.success(request, "✅ Purchase successful! Your order has been placed.")
    return redirect("home")
