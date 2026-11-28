from rest_framework.generics import RetrieveAPIView,RetrieveUpdateAPIView
from account.serializers import ProfileSerializer
from account.models import User
# Create your views here.
    
class UserDashboardUpdateView(RetrieveUpdateAPIView):
    serializer_class=ProfileSerializer

    def get_object(self):
        return self.request.user.user