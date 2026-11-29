from allauth.account.adapter import DefaultAccountAdapter


# UD5.5 - Completar el ciclo de alta con el modelo personalizado de UD5.1.
# Fuente: https://docs.allauth.org/en/latest/account/adapter.html
class IronGymAccountAdapter(DefaultAccountAdapter):
    def save_user(self, request, user, form, commit=True):
        user = super().save_user(request, user, form, commit=False)
        user.activo = True
        user.is_active = True
        if commit:
            user.save()
        return user
