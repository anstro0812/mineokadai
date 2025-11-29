from django.shortcuts import render

from django.views.generic import TemplateView,FormView,ListView,CreateView,DeleteView


from django.urls import reverse_lazy

from .forms import ContactForm

from django.contrib import messages

from django.core.mail import EmailMessage

from .models import Words


from .forms import WordRegistration

from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required


class IndexView(TemplateView):
    template_name = 'index.html'

@method_decorator(login_required, name='dispatch')
class TangoView(ListView):
    model = Words
    template_name = 'tango.html'
    paginate_by = 1

    def get_queryset(self):
        return Words.objects.filter(user=self.request.user)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        queryset = self.get_queryset()

        # word が空でないレコードがあるか？
        has_word = queryset.exclude(word="").exists()

        context["has_word"] = has_word
        return context


class TourokuSuccessView(TemplateView):
    template_name = 'touroku_done.html'


@method_decorator(login_required, name='dispatch')
class TourokuView(CreateView):
    form_class = WordRegistration
    template_name = 'touroku.html'
    success_url = reverse_lazy('kadaiapp:set_done')

    def form_valid(self, form):
        # フォームの保存前に user を設定
        form.instance.user = self.request.user
        return super().form_valid(form)


class WordDeleteView(DeleteView):
    model = Words
    template_name = 'delete.html' 
    success_url = reverse_lazy('kadaiapp:tango')


class ContactView(FormView):
    template_name = 'contact.html'

    form_class =ContactForm

    success_url = reverse_lazy('kadaiapp:contact')

    def form_valid(self, form):
        name = form.cleaned_data['name']
        email = form.cleaned_data['email'] 
        title = form.cleaned_data['title']
        message = form.cleaned_data['message']

        subject = 'お問い合わせ:{}'.format(title)
        message = \
            '送信者名:{0}\nメールアドレス:{1}\nタイトル{2}\nメッセージ:\n{3}'\
            .format(name,email,title,message)
        
        from_email = 'mitentist0812@gmail.com'

        to_list = ['mitentist0812@gmail.com']

        message = EmailMessage(subject=subject,
                               body=message,
                               from_email=from_email,
                               to=to_list,
                               )
        message.send()
        messages.success(
            self.request,'お問い合わせは正常に送信されました。')
        return super().form_valid(form)