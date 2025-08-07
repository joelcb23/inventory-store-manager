from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Brand, Category, Product
from .serializers import BrandSerializer, CategorySerializer, ProductSerializer

# Create your views here.


class BrandViewSet(ModelViewSet):
    """
    API endpoint that allows brands to be viewed or edited.

    list:
        Get a list of all brands.

        This action is meant to be used when you need to get a list of all
        brands.

        Returns:
            rest_framework.response.Response: A response object containing a
                list of brands. Each brand is serialized using the
                BrandSerializer.

    create:
        Create a new brand.

        This action is meant to be used when you need to create a new brand.
        The request data is validated using the BrandSerializer.

        Returns:
            rest_framework.response.Response: A response object containing the
                serialized brand data.

    retrieve:
        Get a single brand.

        This action is meant to be used when you need to get a single brand.
        The pk parameter is the id of the brand.

        Returns:
            rest_framework.response.Response: A response object containing the
                serialized brand data.

    update:
        Update a brand.

        This action is meant to be used when you need to update a brand.
        The pk parameter is the id of the brand. The request data is validated
        using the BrandSerializer.

        Returns:
            rest_framework.response.Response: A response object containing the
                serialized brand data.

    partial_update:
        Partially update a brand.

        This action is meant to be used when you need to partially update a
        brand. The pk parameter is the id of the brand. The request data is
        validated using the BrandSerializer.

        Returns:
            rest_framework.response.Response: A response object containing the
                serialized brand data.

    destroy:
        Delete a brand.

        This action is meant to be used when you need to delete a brand.
        The pk parameter is the id of the brand.

        Returns:
            rest_framework.response.Response: A response object containing a
                success message.

    """
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer

    @action(detail=True, methods=["get"], url_path="products")
    def get_products(self, request, pk=None):
        """
        Get a list of products related to a brand.

        This action is meant to be used when you need to get a list of products
        that belong to a brand. The pk parameter is the id of the brand.

        Returns:
            rest_framework.response.Response: A response object containing a
                list of products. Each product is serialized using the
                ProductSerializer.
        """
        brand = self.get_object()
        products = Product.objects.filter(brand=brand)
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)


class CategoryViewSet(ModelViewSet):
    """
    API endpoint that allows categories to be viewed or edited.

    list:
        Get a list of all categories.

        Returns:
            rest_framework.response.Response: A response object containing a
                list of categories. Each category is serialized using the
                CategorySerializer.

    retrieve:
        Get a single category.

        The pk parameter is the id of the category.

        Returns:
            rest_framework.response.Response: A response object containing the
                serialized category data.

    create:
        Create a new category.

        The request data is validated using the CategorySerializer.

        Returns:
            rest_framework.response.Response: A response object containing the
                serialized category data.

    update:
        Update a category.

        This action is meant to be used when you need to update a category.
        The pk parameter is the id of the category. The request data is
        validated using the CategorySerializer.

        Returns:
            rest_framework.response.Response: A response object containing the
                serialized category data.

    partial_update:
        Partially update a category.

        This action is meant to be used when you need to partially update a
        category. The pk parameter is the id of the category. The request data
        is validated using the CategorySerializer.

        Returns:
            rest_framework.response.Response: A response object containing the
                serialized category data.

    destroy:
        Delete a category.

        This action is meant to be used when you need to delete a category.
        The pk parameter is the id of the category.

        Returns:
            rest_framework.response.Response: A response object containing a
                success message.
    """
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    @action(detail=True, methods=["get"], url_path="products")
    def get_products(self, request, pk=None):
        """
        Get a list of products related to a category.

        This action is meant to be used when you need to get a list of products
        that belong to a category. The pk parameter is the id of the category.

        Returns:
            rest_framework.response.Response: A response object containing a
                list of products. Each product is serialized using the
                ProductSerializer.
        """
        category = self.get_object()
        products = Product.objects.filter(category=category)
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)


class ProductViewSet(ModelViewSet):
    """
    API endpoint that allows products to be viewed or edited.

    list:
        Get a list of all products.

        This action is meant to be used when you need to get a list of all
        products.

        Returns:
            rest_framework.response.Response: A response object containing a
                list of products. Each product is serialized using the
                ProductSerializer.

    create:
        Create a new product.

        This action is meant to be used when you need to create a new product.
        The request data is validated using the ProductSerializer.

        Returns:
            rest_framework.response.Response: A response object containing the
                serialized product data.

    retrieve:
        Get a single product.

        This action is meant to be used when you need to get a single product.
        The pk parameter is the id of the product.

        Returns:
            rest_framework.response.Response: A response object containing the
                serialized product data.

    update:
        Update a product.

        This action is meant to be used when you need to update a product.
        The pk parameter is the id of the product. The request data is validated
        using the ProductSerializer.

        Returns:
            rest_framework.response.Response: A response object containing the
                serialized product data.

    partial_update:
        Partially update a product.

        This action is meant to be used when you need to partially update a
        product. The pk parameter is the id of the product. The request data is
        validated using the ProductSerializer.

        Returns:
            rest_framework.response.Response: A response object containing the
                serialized product data.

    destroy:
        Delete a product.

        This action is meant to be used when you need to delete a product.
        The pk parameter is the id of the product.

        Returns:
            rest_framework.response.Response: A response object containing a
                success message.
    """

    queryset = Product.objects.all()
    serializer_class = ProductSerializer
