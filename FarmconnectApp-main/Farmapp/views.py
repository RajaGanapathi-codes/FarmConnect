from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Crop, Utale, Consumer, Cart
from django.db.models import Q

# Home Page View
def home(request):
    return render(request, 'home.html', {'deepak': 'hi'})


# Admin (Farmer) Signup View
def signupadmin(request):
    if request.method == 'POST':
        admin_name = request.POST.get('admin-name')
        admin_password = request.POST.get('admin-password')
        
        new_admin = Utale(name=admin_name, pd=admin_password)
        new_admin.save()
        
        return render(request, "signupadmin.html", {"msg": "Signup success"})
    return render(request, 'signupadmin.html')


# Admin (Farmer) Login View
def loginadmin(request):
    if request.method == 'POST':
        admin_name = request.POST.get('admin-name')
        admin_password = request.POST.get('admin-password')

        try:
            admin = Utale.objects.get(name=admin_name)
            if admin.pd == admin_password:
                request.session['admin_id'] = admin.id
                messages.success(request, "Login successful!")
                return redirect('farmerpage')
            else:
                messages.error(request, "Invalid credentials")
                return render(request, 'loginadmin.html', {'ans': 'Invalid credentials'})
        except Utale.DoesNotExist:
            messages.error(request, "Admin not found")

    return render(request, 'loginadmin.html')


# Farmer Page for Adding Crops
def farmerpage(request):
    if request.method == 'POST':
        crop_name = request.POST['crop-name']
        crop_price = request.POST['price']
        crop_pincode = request.POST['pincode']
        crop_mobile = request.POST['mobile-number']
        crop_description = request.POST['description']
        crop_image = request.FILES['image']
        
        admin = Utale.objects.get(id=request.session['admin_id'])  # Current farmer/admin
        
        # Create a new crop entry
        new_crop = Crop(
            name=crop_name,
            price=crop_price,
            pincode=crop_pincode,
            description=crop_description,
            image=crop_image,
            mobile_number=crop_mobile,
            admin=admin
        )
        new_crop.save()
        messages.success(request, "Crop details uploaded successfully!")
        return redirect('display_crops')

    return render(request, 'farmerpage.html')


# Display Crops for a Logged-in Farmer
def display_crops(request):
    admin_id = request.session.get('admin_id')
    
    if admin_id:
        crops = Crop.objects.filter(admin_id=admin_id)  # Fetch crops for the logged-in farmer
    else:
        crops = Crop.objects.none()
    
    return render(request, 'display_crops.html', {'crops': crops})


# Update Crop Details
def update_crop(request, crop_id):
    crop = get_object_or_404(Crop, id=crop_id)
    
    if request.method == 'POST':
        crop.name = request.POST['crop-name']
        crop.price = request.POST['price']
        crop.pincode = request.POST['pincode']
        crop.mobile_number = request.POST['mobile-number']
        crop.description = request.POST['description']
        
        if 'image' in request.FILES:
            crop.image = request.FILES['image']
        
        crop.save()
        messages.success(request, "Crop details updated successfully!")
        return redirect('display_crops')

    return render(request, 'update_crop.html', {'crop': crop})


# Delete Crop
def delete_crop(request, crop_id):
    crop = get_object_or_404(Crop, id=crop_id)
    crop.delete()
    messages.success(request, "Crop deleted successfully!")
    return redirect('display_crops')


# Consumer Signup View
def signupconsumer(request):
    if request.method == 'POST':
        consumer_name = request.POST.get('consumer-name')
        consumer_password = request.POST.get('consumer-password')
        consumer_pin = request.POST.get('consumer-pin')
        
        new_consumer = Consumer(name=consumer_name, pdd=consumer_password, pin=consumer_pin)
        new_consumer.save()
        
        return render(request, "consumersignup.html", {"msg": "Signup success"})
    return render(request, 'consumersignup.html')


# Consumer Login View
def loginconsumer(request):
    if request.method == 'POST':
        consumer_name = request.POST.get('con-name')
        consumer_password = request.POST.get('con-password')

        try:
            consumer = Consumer.objects.get(name=consumer_name)
            if consumer.pdd == consumer_password:
                request.session['con_id'] = consumer.id
                messages.success(request, "Login successful!")
                return redirect('display_farmer_crops')
            
                
        except Consumer.DoesNotExist:
            messages.error(request, "Consumer not found")
            return render(request, 'consumerlogin.html', {'ans': 'Invalid credentials'})

    return render(request, 'consumerlogin.html')


# Display Crops for Consumers (based on their pincode or search by pincode)
def display_farmer_crops(request):
    consumer_id = request.session.get('con_id')
    
    if consumer_id:
        consumer = Consumer.objects.get(id=consumer_id)
        consumer_pincode = consumer.pin

        # Get crops matching the consumer's pincode or nearby areas
        crops = Crop.objects.filter(Q(pincode=consumer_pincode) | Q(pincode__startswith=str(consumer_pincode)[:4]))

        # Search crops by pincode
        if 'search-pincode' in request.GET:
            search_pincode = request.GET.get('search-pincode')
            crops = Crop.objects.filter(pincode=search_pincode)

        return render(request, 'consumer_crops.html', {'crops': crops, 'consumer_pincode': consumer_pincode})
    
    return redirect('loginconsumer')


# Add to Cart Functionality
def add_to_cart(request, crop_id):
    consumer_id = request.session.get('con_id')
    if not consumer_id:
        return redirect('loginconsumer')

    consumer = get_object_or_404(Consumer, id=consumer_id)
    crop = get_object_or_404(Crop, id=crop_id)

    # Check if the cart item already exists, else create a new one
    cart_item, created = Cart.objects.get_or_create(consumer=consumer, crop=crop)

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    messages.success(request, f"{crop.name} has been added to your cart.")
    return redirect('view_cart')


# Remove from Cart Functionality
def remove_from_cart(request, cart_item_id):
    cart_item = get_object_or_404(Cart, id=cart_item_id)
    cart_item.delete()
    messages.success(request, "Item removed from cart.")
    return redirect('view_cart')


# View Cart Functionality
def view_cart(request):
    consumer_id = request.session.get('con_id')
    if not consumer_id:
        return redirect('loginconsumer')

    consumer = get_object_or_404(Consumer, id=consumer_id)
    cart_items = Cart.objects.filter(consumer=consumer)

    return render(request, 'view_cart.html', {'cart_items': cart_items})



from django.shortcuts import render, get_object_or_404
from .models import Crop

# View for displaying farmer's details
def view_farmer_details(request, crop_id):
    crop = get_object_or_404(Crop, id=crop_id)
    farmer = crop.admin  # Fetch the admin (farmer) who uploaded the crop

    return render(request, 'farmer_details.html', {'crop': crop, 'farmer': farmer})


