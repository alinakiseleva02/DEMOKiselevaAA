from django.urls import reverse_lazy
from django.views.generic import ListView, FormView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from .models import Service, Request, Review
from .forms import RequestForm, CustomUserCreationForm

class ServiceListView(ListView):
    model = Service
    template_name = 'services.html'
    context_object_name = 'services'
    paginate_by = 3

class RequestCreateView(LoginRequiredMixin, FormView):
    form_class = RequestForm 
    template_name = 'new_request.html'
    success_url = reverse_lazy('account')

    def form_valid(self, form):
        req = form.save(commit=False)
        req.user = self.request.user
        req.save()
        messages.success(self.request, 'Заявка успешно создана и отправлена на согласование!')
        return super().form_valid(form)

class PersonalAccountView(LoginRequiredMixin, ListView):
    model = Request
    template_name = 'account.html'
    context_object_name = 'requests'

    def get_queryset(self):
        return Request.objects.filter(user=self.request.user).select_related('service', 'review').order_by('-created_at')

    def post(self, request, *args, **kwargs):
        request_id = request.POST.get('request_id')
        text = request.POST.get('text')
        
        req = get_object_or_404(Request, id=request_id, user=request.user)
        
        if req.status == 2:
            if not Review.objects.filter(request=req).exists():
                Review.objects.create(request=req, text=text)
                messages.success(request, 'Спасибо за ваш отзыв!')
            else:
                messages.error(request, 'Вы уже оставили отзыв к этой заявке.')
        else:
            messages.error(request, 'Оставить отзыв можно только после завершения обучения.')
            
        return redirect('account')

class MyRegistrationView(FormView):
    form_class = CustomUserCreationForm
    template_name = "registration.html"
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        form.save()
        messages.success(self.request, 'Регистрация прошла успешно! Теперь вы можете войти.')
        return super().form_valid(form)