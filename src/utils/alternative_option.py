from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from enum import Enum
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

#  NOT IN USE JUST A CONCEPT

class EventType(Enum):
    """Enumeration of supported event types"""
    USER_REGISTRATION = "user_registration"
    PAYMENT_PROCESSED = "payment_processed"
    ORDER_CREATED = "order_created"
    PRODUCT_UPDATED = "product_updated"
    CUSTOMER_PROFILE = "customer_profile"


class BaseTransformer(ABC):
    """Abstract base class for all data transformers"""

    @abstractmethod
    def supports(self, event_type: str, data: Dict[str, Any]) -> bool:
        """Check if this transformer can handle the given event type and data"""
        pass

    @abstractmethod
    def transform(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Transform the input data and return the transformed result"""
        pass


class UserRegistrationTransformer(BaseTransformer):
    """Transformer for user registration events"""

    def supports(self, event_type: str, data: Dict[str, Any]) -> bool:
        return event_type == EventType.USER_REGISTRATION.value

    def transform(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Transform user registration data"""
        return {
            "user_id": data.get("id"),
            "full_name": f"{data.get('first_name', '')} {data.get('last_name', '')}".strip(),
            "email": data.get("email", "").lower(),
            "registration_date": data.get("created_at"),
            "is_verified": data.get("email_verified", False),
            "source": data.get("registration_source", "web")
        }


class PaymentTransformer(BaseTransformer):
    """Transformer for payment processing events"""

    def supports(self, event_type: str, data: Dict[str, Any]) -> bool:
        return event_type == EventType.PAYMENT_PROCESSED.value

    def transform(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Transform payment data"""
        return {
            "transaction_id": data.get("payment_id"),
            "amount_cents": int(data.get("amount", 0) * 100),
            "currency": data.get("currency", "USD").upper(),
            "payment_method": data.get("method", "unknown"),
            "status": data.get("status", "pending").lower(),
            "customer_id": data.get("customer_id"),
            "processed_at": data.get("timestamp")
        }


class OrderTransformer(BaseTransformer):
    """Transformer for order creation events"""

    def supports(self, event_type: str, data: Dict[str, Any]) -> bool:
        return event_type == EventType.ORDER_CREATED.value

    def transform(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Transform order data"""
        items = data.get("items", [])
        total_quantity = sum(item.get("quantity", 0) for item in items)

        return {
            "order_id": data.get("id"),
            "customer_id": data.get("customer_id"),
            "total_amount": data.get("total"),
            "item_count": len(items),
            "total_quantity": total_quantity,
            "order_status": data.get("status", "pending"),
            "shipping_address": {
                "street": data.get("shipping", {}).get("address"),
                "city": data.get("shipping", {}).get("city"),
                "country": data.get("shipping", {}).get("country")
            },
            "created_at": data.get("created_at")
        }


class ProductTransformer(BaseTransformer):
    """Transformer for product update events"""

    def supports(self, event_type: str, data: Dict[str, Any]) -> bool:
        return event_type == EventType.PRODUCT_UPDATED.value

    def transform(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Transform product data"""
        return {
            "product_id": data.get("id"),
            "name": data.get("name"),
            "category": data.get("category", "uncategorized"),
            "price": data.get("price"),
            "in_stock": data.get("inventory_count", 0) > 0,
            "inventory_level": data.get("inventory_count", 0),
            "last_updated": data.get("updated_at"),
            "tags": data.get("tags", [])
        }


class DataTransformationProcessor:
    """Main processor that coordinates transformation of different event types"""

    def __init__(self):
        self.transformers: list[BaseTransformer] = []
        self._register_default_transformers()

    def _register_default_transformers(self):
        """Register all default transformers"""
        self.transformers.extend([
            UserRegistrationTransformer(),
            PaymentTransformer(),
            OrderTransformer(),
            ProductTransformer()
        ])
        logger.info(f"Registered {len(self.transformers)} transformers")

    def register_transformer(self, transformer: BaseTransformer):
        """Register a custom transformer"""
        self.transformers.append(transformer)
        logger.info(f"Registered custom transformer: {transformer.__class__.__name__}")

    def find_transformer(self, event_type: str, data: Dict[str, Any]) -> Optional[BaseTransformer]:
        """Find the appropriate transformer for the given event type and data"""
        for transformer in self.transformers:
            if transformer.supports(event_type, data):
                return transformer
        return None

    def transform(self, event_type: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main entrypoint method for data transformation.

        Args:
            event_type: The type of event to transform
            data: The raw data to transform

        Returns:
            Transformed data dictionary

        Raises:
            ValueError: If no suitable transformer is found
        """
        logger.info(f"Processing transformation for event type: {event_type}")

        transformer = self.find_transformer(event_type, data)
        if not transformer:
            raise ValueError(f"No transformer found for event type: {event_type}")

        try:
            transformed_data = transformer.transform(data)
            logger.info(f"Successfully transformed data using {transformer.__class__.__name__}")
            return transformed_data
        except Exception as e:
            logger.error(f"Error transforming data with {transformer.__class__.__name__}: {str(e)}")
            raise


class DataTransformationService:
    """Entry point service for data transformation operations"""

    def __init__(self):
        self.processor = DataTransformationProcessor()

    def process_event(self, event_type: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main entrypoint method for the service.

        Args:
            event_type: The type of event to process
            data: The raw event data

        Returns:
            Transformed data ready for downstream processing
        """
        return self.processor.transform(event_type, data)

    def add_custom_transformer(self, transformer: BaseTransformer):
        """Add a custom transformer to the service"""
        self.processor.register_transformer(transformer)


# Example usage
if __name__ == "__main__":
    # Initialize the service
    service = DataTransformationService()

    # Example user registration event
    user_data = {
        "id": "user_123",
        "first_name": "John",
        "last_name": "Doe",
        "email": "JOHN.DOE@EXAMPLE.COM",
        "created_at": "2025-07-18T10:30:00Z",
        "email_verified": True,
        "registration_source": "mobile_app"
    }

    # Transform the data
    try:
        transformed = service.process_event(EventType.USER_REGISTRATION.value, user_data)
        print("Transformed user data:", transformed)
    except ValueError as e:
        print(f"Error: {e}")

    # Example payment event
    payment_data = {
        "payment_id": "pay_456",
        "amount": 99.99,
        "currency": "usd",
        "method": "credit_card",
        "status": "COMPLETED",
        "customer_id": "cust_789",
        "timestamp": "2025-07-18T10:35:00Z"
    }

    try:
        transformed = service.process_event(EventType.PAYMENT_PROCESSED.value, payment_data)
        print("Transformed payment data:", transformed)
    except ValueError as e:
        print(f"Error: {e}")