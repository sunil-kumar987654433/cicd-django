from rest_framework.viewsets import ModelViewSet
from product.models import Product, ProductImage
from api.product.serializers import ProductSerializers
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework.parsers import FormParser, MultiPartParser, JSONParser
from drf_spectacular.utils import extend_schema


class ProductViewSet(ModelViewSet):
    parser_classes = [ MultiPartParser]
    queryset = Product.objects.all()
    serializer_class = ProductSerializers
    permission_classes = [IsAuthenticated]
    http_method_names = ['post']


    @extend_schema(
        request={
            "multipart/form-data": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "price": {"type": "number"},
                    "discount": {"type": "number"},
                    "uploaded_image": {
                        "type": "array",
                        "items": {"type": "string", "format": "binary"},
                    },
                },
                "required": ["name", "uploaded_image"],
            }
        }
    )

    def create(self, request, *args, **kwargs):
            print("content type: ", request.content_type)
            print("files: ", request.FILES)
            print("keys:",request.data.keys())
            return super().create(request, *args, **kwargs)