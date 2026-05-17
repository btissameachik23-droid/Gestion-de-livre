from django.shortcuts import render, redirect, get_object_or_404
from .models import Livre
from .forms import LivreForm
from django.contrib.auth.decorators import login_required

# 1. عرض مع البحث
def liste_livres(request):
    query = request.GET.get('q')
    if query:
        books = Livre.objects.filter(titre__icontains=query, disponible=True)
    else:
        books = Livre.objects.filter(disponible=True)
    return render(request, 'catalog/index.html', {'books': books})


def welcome(request):
    return render(request, 'catalog/welcome.html')

# 2. إضافة
@login_required
def ajouter_livre(request):
    if request.method == 'POST':
        form = LivreForm(request.POST, request.FILES)
        if form.is_valid():
            livre = form.save(commit=False)
            livre.vendeur = request.user
            livre.save()
            return redirect('home')
    else:
        form = LivreForm()
    return render(request, 'catalog/ajouter_livre.html', {'form': form})

# 3. تعديل
@login_required
def modifier_livre(request, id):
    livre = get_object_or_404(Livre, id=id)
    if livre.vendeur != request.user and not request.user.is_superuser:
        return redirect('home')
    if request.method == 'POST':
        form = LivreForm(request.POST, request.FILES, instance=livre)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = LivreForm(instance=livre)
    return render(request, 'catalog/ajouter_livre.html', {'form': form, 'edit_mode': True})

# 4. حذف (تأكدي بلي هادي كاينة!)
@login_required
def supprimer_livre(request, id):
    livre = get_object_or_404(Livre, id=id)
    if livre.vendeur == request.user or request.user.is_superuser:
        livre.delete()
    return redirect('home')


@login_required
def dashboard(request):
    # هاد الصفحة غايدخل ليها غير اللي مكونيكطي
    return render(request, 'catalog/dashboard.html')
from .models import Livre, Categorie # تأكدي بلي دايرة ليهم Import

@login_required
def dashboard(request):
    # كتحسبو شحال من كتاب وشحال من كاتيغوري كاينين
    total_livres = Livre.objects.count()
    total_categories = Categorie.objects.count()
    
    # كنقدرو نزيدو حتى شحال من كتاب متباع (Is Vendu)
    livres_vendus = Livre.objects.filter(is_vendu=True).count()
    
    context = {
        'total_livres': total_livres,
        'total_categories': total_categories,
        'livres_vendus': livres_vendus,
    }
    
    return render(request, 'catalog/dashboard.html', context)
