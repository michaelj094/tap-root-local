def user_profile(request):
    if request.user.is_authenticated:
        try:
            return {'user_profile': request.user.user_profile}
        except AttributeError:
            return {'user_profile': None}
    return {'user_profile': None}
