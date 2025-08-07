from rest_framework import serializers
from .models import Brand, Category, Product


class BrandSerializer(serializers.ModelSerializer):
    """
    Serializer for Brand model
    fields:
        name: CharField, required
        created_at: DateTimeField, read only
    """
    class Meta:
        model = Brand
        fields = "__all__"
        read_only_fields = ("created_at",)

    def create(self, validated_data):
        """
        Create a new Brand with validated data.

        Validates the data, ensuring the name is a non-empty string and does not
        already exist. Converts the name to lowercase before creation.

        Args:
            validated_data (dict): Validated data from the serializer

        Returns:
            Brand: The newly created Brand

        Raises:
            serializers.ValidationError: If the name is empty or already exists
        """

        name = validated_data.get("name")
        if name is None or not isinstance(name, str) or name.strip().lower() == "":
            raise serializers.ValidationError("Brand name cannot be empty")
        if Brand.objects.filter(name=name.lower()).exists():
            raise serializers.ValidationError("Brand already exists")
        validated_data["name"] = name.lower()
        return super().create(validated_data)

    def updated(self, validated_data):
        """
        Update an existing Brand with validated data.

        Validates the data, ensuring the name is a non-empty string and does not
        already exist. Converts the name to lowercase before creation.

        Args:
            validated_data (dict): Validated data from the serializer

        Returns:
            Brand: The updated Brand

        Raises:
            serializers.ValidationError: If the name is empty or already exists
        """

        name = validated_data.get("name")
        if name is None or not isinstance(name, str) or name.strip().lower() == "":
            raise serializers.ValidationError("Brand name cannot be empty")
        if Brand.objects.filter(name=name.lower()).exists():
            raise serializers.ValidationError("Brand already exists")
        validated_data["name"] = name.lower()
        return super().update(validated_data)


class CategorySerializer(serializers.ModelSerializer):
    """
    Serializer for Category model
    fields:
        name: CharField, required
        created_at: DateTimeField, read only
    """
    class Meta:
        model = Category
        fields = "__all__"
        read_only_fields = ("created_at",)

    def create(self, validated_data):
        """
        Create a new Category with validated data.

        Validates the data, ensuring the name is a non-empty string and does not
        already exist. Converts the name to lowercase before creation.

        Args:
            validated_data (dict): Validated data from the serializer

        Returns:
            Category: The newly created Category

        Raises:
            serializers.ValidationError: If the name is empty or already exists
        """

        name = validated_data.get("name")
        if name is None or not isinstance(name, str) or name.strip().lower() == "":
            raise serializers.ValidationError("Category name cannot be empty")
        if Category.objects.filter(name=name.lower()).exists():
            raise serializers.ValidationError("Category already exists")
        validated_data["name"] = name.lower()
        return super().create(validated_data)

    def update(self, validated_data):
        """
        Update an existing Category with validated data.

        Validates the data, ensuring the name is a non-empty string and does not
        already exist. Converts the name to lowercase before creation.

        Args:
            validated_data (dict): Validated data from the serializer

        Returns:
            Category: The updated Category

        Raises:
            serializers.ValidationError: If the name is empty or already exists
        """

        name = validated_data.get("name")
        if name is None or not isinstance(name, str) or name.strip().lower() == "":
            raise serializers.ValidationError("Category name cannot be empty")
        if Category.objects.filter(name=name.lower()).exists():
            raise serializers.ValidationError("Category already exists")
        validated_data["name"] = name.lower()
        return super().update(validated_data)


class ProductSerializer(serializers.ModelSerializer):
    brand = serializers.CharField()
    category = serializers.CharField()
    """
    Serializer for Product model
    parameters
        model: Product

    fields
        name: CharField, required
        price: DecimalField, required
        stock: PositiveIntegerField, required
        brand: ForeignKey, required
        categories: ManyToManyField, required
        created_at: DateTimeField, read only
    """
    class Meta:
        model = Product
        fields = "__all__"
        read_only_fields = ("created_at",)

    def create(self, validated_data):
        """
        Create a new Product with validated data

        Validates the data, and strips and lowercases the name, brand, and
        category. Checks if the brand and category exist, and raises a
        ValidationError if they do not.

        Args:
            validated_data (dict): Validated data from the serializer

        Returns:
            Product: The newly created Product

        Raises:
            serializers.ValidationError: If the data is invalid
        """
        try:
            name = validated_data["name"].strip().lower()
            brand = validated_data["brand"].strip().lower()
            category = validated_data["category"].strip().lower()

            validated_data["name"] = name
            validated_data["brand"] = Brand.objects.get(name=brand)
            validated_data["category"] = Category.objects.get(name=category)
        except KeyError as e:
            raise serializers.ValidationError(f"Missing key: {e}")
        except Brand.DoesNotExist:
            raise serializers.ValidationError("Brand does not exist")
        except Category.DoesNotExist:
            raise serializers.ValidationError("Category does not exist")

        return super().create(validated_data)

    def update(self, instance, validated_data):
        """
        Update an existing Product with validated data

        Validates the data, and strips and lowercases the name, brand, and
        category. Checks if the brand and category exist, and raises a
        ValidationError if they do not.

        Args:
            instance (Product): The Product to update
            validated_data (dict): Validated data from the serializer

        Returns:
            Product: The updated Product

        Raises:
            serializers.ValidationError: If the data is invalid
        """
        if "name" in validated_data:
            name = validated_data["name"].strip().lower()
            validated_data["name"] = name
        if "brand" in validated_data:
            brand = validated_data["brand"].strip().lower()
            try:
                validated_data["brand"] = Brand.objects.get(name=brand)
            except Brand.DoesNotExist:
                raise serializers.ValidationError("Brand does not exist")
        if "category" in validated_data:
            category = validated_data["category"].strip().lower()
            try:
                validated_data["category"] = Category.objects.get(
                    name=category)
            except Category.DoesNotExist:
                raise serializers.ValidationError("Category does not exist")

        return super().update(instance, validated_data)
