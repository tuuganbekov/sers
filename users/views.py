from rest_framework import response, status, generics, viewsets
from rest_framework.decorators import api_view

from .models import User
from .serializers import UserSerializer, UserModelSerializer


@api_view(["GET", "POST"])
def get_create_users(request):
    if request.method == 'GET':
        users = User.objects.all()
        print(f"users: {users}")
        print(f"users type: {type(users)}")
        serializer = UserSerializer(users, many=True)  # serialization
        print(f"serializer data: {serializer.data}")
        return response.Response(serializer.data, status=status.HTTP_200_OK)
    else:
        serializer = UserSerializer(data=request.data)  # deserialization
        if serializer.is_valid():
            print(f"validated data: {serializer.validated_data}")
            serializer.save()
            return response.Response({"msg": "ok"})
        else:
            return response.Response(serializer.errors)
        

@api_view(["GET", "PUT", "PATCH", "DELETE"])
def detail_users(request, pk):
    try:
        user = User.objects.get(id=pk)
    except User.DoesNotExist:
        return response.Response({"msg": "User not found"}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        print(f"users: {user}")
        print(f"users type: {type(user)}")
        serializer = UserSerializer(user)  # serialization
        print(f"serializer data: {serializer.data}")
        return response.Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "PUT":
        serializer = UserSerializer(instance=user, data=request.data)  # deserialization
        if serializer.is_valid():
            print(f"validated data: {serializer.validated_data}")
            serializer.save()
            return response.Response({"msg": "ok", "method": "PUT"})
        else:
            return response.Response(serializer.errors)
    elif request.method == "PATCH":
        serializer = UserSerializer(instance=user, data=request.data, partial=True)  # deserialization
        if serializer.is_valid():
            print(f"validated data: {serializer.validated_data}")
            serializer.save()
            return response.Response({"msg": "ok", "method": "PATCH"})
        else:
            return response.Response(serializer.errors)
    else:
        user.delete()
        return response.Response({"msg": "User successfully deleted"})
    

# generics
class UserAPIView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserModelSerializer

    # Rewrite list method for GET request
    def get_queryset(self):
        name = self.request.query_params.get("name", None)
        if name:
            return User.objects.filter(name__icontains=name)
        return User.objects.filter(is_active=True)

    # Rewrite create method for Post request
    def perform_create(self, serializer):
        data = serializer.validated_data
        age = data.get("age")
        if age < 18:
            age = 18
            serializer.save(age=age)
        else:
            serializer.save()


class UserDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserModelSerializer

    def get_object(self):  # for getting 1 user custom logic
        return super().get_object()

    def perform_update(self, serializer):
        return super().perform_update(serializer)
    
    def perform_destroy(self, instance):
        return super().perform_destroy(instance)


# ModelViewSets
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserModelSerializer
