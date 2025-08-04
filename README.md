# E-Commerce Analytics Backend

A comprehensive FastAPI-based e-commerce backend that demonstrates customer management, marketing campaign tracking, order processing, and business analytics. This project serves as a showcase for a complete e-commerce data model with real-world business intelligence capabilities.

## 🚀 Features

### Core Functionality

- **Customer Management**: Complete CRUD operations with demographic tracking
- **Marketing Campaigns**: Campaign metadata, ad spend tracking, and performance analytics
- **Order Processing**: Order creation with line items and revenue tracking
- **Product Catalog**: Product management with sales analytics
- **Attribution Tracking**: Customer acquisition and conversion attribution
- **Business Analytics**: Comprehensive dashboard with key metrics

### Key Analytics

- Customer Lifetime Value (CLV) analysis
- Campaign ROI and Customer Acquisition Cost (CAC)
- Revenue trends and monthly breakdowns
- Product performance and top sellers
- Customer segmentation by region and channel
- Marketing attribution and conversion tracking

## 🛠 Technology Stack

- **Framework**: FastAPI (Python 3.9+)
- **Database**: SQLite with SQLAlchemy ORM
- **Validation**: Pydantic for request/response schemas
- **Documentation**: Automatic OpenAPI/Swagger docs
- **Architecture**: Clean separation with CRUD operations and API routes

## 📁 Project Structure

```
demo_repo/
├── schema.sql                    # Database schema definition
├── requirements.txt              # Python dependencies
├── main.py                      # FastAPI application entry point
├── database.py                  # Database connection and session management
├── models.py                    # SQLAlchemy ORM models
├── schemas.py                   # Pydantic validation schemas
├── crud/                        # Database operations
│   ├── __init__.py
│   ├── customers.py             # Customer CRUD operations
│   ├── campaigns.py             # Campaign and marketing CRUD
│   ├── orders.py                # Order and revenue CRUD
│   └── products.py              # Product catalog CRUD
├── api/                         # FastAPI route handlers
│   ├── __init__.py
│   ├── customers.py             # Customer API endpoints
│   ├── campaigns.py             # Campaign API endpoints
│   ├── orders.py                # Order API endpoints
│   └── analytics.py             # Analytics and dashboard endpoints
└── data/                        # Database files (auto-created)
    └── ecommerce.db
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python main.py
```

Or using uvicorn directly:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 3. Initialize Sample Data

```bash
curl -X POST "http://localhost:8000/init-sample-data"
```

### 4. Access API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## 📊 API Endpoints

### Customers (`/customers`)

- `GET /customers/` - List customers with pagination
- `POST /customers/` - Create new customer
- `GET /customers/{customer_id}` - Get customer details
- `PUT /customers/{customer_id}` - Update customer
- `DELETE /customers/{customer_id}` - Delete customer
- `GET /customers/{customer_id}/analytics` - Customer analytics
- `GET /customers/region/{region}` - Customers by region
- `GET /customers/repeat-customers/` - Repeat customers
- `GET /customers/acquisition-channel/{channel}` - Customers by channel

### Campaigns (`/campaigns`)

- `GET /campaigns/` - List campaigns
- `POST /campaigns/` - Create new campaign
- `GET /campaigns/{campaign_name}` - Get campaign details
- `PUT /campaigns/{campaign_name}` - Update campaign
- `DELETE /campaigns/{campaign_name}` - Delete campaign
- `GET /campaigns/{campaign_name}/analytics` - Campaign performance
- `GET /campaigns/platform/{platform}` - Campaigns by platform
- `GET /campaigns/active/` - Active campaigns
- `POST /campaigns/{campaign_name}/ad-spend` - Add ad spend data
- `GET /campaigns/{campaign_name}/ad-spend` - Get ad spend data
- `POST /campaigns/{campaign_name}/acquisition` - Add acquisition data
- `GET /campaigns/{campaign_name}/acquisition` - Get acquisition data

### Orders (`/orders`)

- `GET /orders/` - List orders with pagination
- `POST /orders/` - Create new order with items
- `GET /orders/{order_id}` - Get order details
- `PUT /orders/{order_id}` - Update order
- `DELETE /orders/{order_id}` - Delete order
- `GET /orders/customer/{customer_id}` - Orders by customer
- `GET /orders/campaign/{campaign_name}` - Orders by campaign
- `GET /orders/date-range/` - Orders by date range
- `GET /orders/analytics/revenue` - Revenue analytics
- `GET /orders/analytics/monthly/{year}` - Monthly revenue breakdown

### Analytics (`/analytics`)

- `GET /analytics/dashboard` - Comprehensive dashboard data
- `GET /analytics/campaign-performance` - Campaign performance comparison
- `GET /analytics/customer-segments` - Customer segmentation data
- `GET /analytics/revenue-trends` - Revenue trends and patterns
- `GET /analytics/product-performance` - Product performance analytics
- `GET /analytics/customer-lifetime-value` - Customer lifetime value analysis

## 💡 Usage Examples

### Create a Customer

```bash
curl -X POST "http://localhost:8000/customers/" \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "CUST004",
    "signup_date": "2023-04-15",
    "age_group": "25-34",
    "gender": "Male",
    "region": "North America",
    "acquisition_channel": "Google",
    "is_repeat_customer": false
  }'
```

### Create a Campaign

```bash
curl -X POST "http://localhost:8000/campaigns/" \
  -H "Content-Type: application/json" \
  -d '{
    "campaign_name": "Spring Collection 2024",
    "platform": "Instagram",
    "start_date": "2024-03-01",
    "end_date": "2024-05-31",
    "target_audience": "Fashion Enthusiasts",
    "creative_type": "Carousel"
  }'
```

### Create an Order

```bash
curl -X POST "http://localhost:8000/orders/" \
  -H "Content-Type: application/json" \
  -d '{
    "order_id": "ORD003",
    "customer_id": "CUST001",
    "order_date": "2024-03-15",
    "acquisition_channel": "Instagram",
    "campaign_name": "Spring Collection 2024",
    "revenue": 199.98,
    "items": [
      {
        "product_id": "PROD001",
        "quantity": 2,
        "unit_price": 99.99
      }
    ]
  }'
```

### Get Dashboard Analytics

```bash
curl -X GET "http://localhost:8000/analytics/dashboard"
```

### Get Campaign Performance

```bash
curl -X GET "http://localhost:8000/analytics/campaign-performance"
```

## 📈 Business Intelligence Features

### Customer Analytics

- Customer lifetime value calculation
- Repeat customer identification
- Regional customer distribution
- Acquisition channel effectiveness

### Marketing Analytics

- Campaign ROI calculation
- Customer acquisition cost (CAC)
- Ad spend efficiency metrics
- Platform performance comparison

### Revenue Analytics

- Monthly revenue trends
- Average order value tracking
- Revenue attribution to campaigns
- Seasonal performance analysis

### Product Analytics

- Top-selling products
- Product category performance
- Sales velocity tracking
- Margin analysis

## 🔧 Development

### Adding New Features

1. **Models**: Add new SQLAlchemy models in `models.py`
2. **Schemas**: Create Pydantic schemas in `schemas.py`
3. **CRUD**: Implement database operations in `crud/`
4. **API**: Add route handlers in `api/`
5. **Documentation**: Update README and add docstrings

### Database Migrations

The current setup uses SQLAlchemy's `create_all()` for simplicity. For production, consider using Alembic for proper database migrations.

### Testing

Add unit tests for CRUD operations and integration tests for API endpoints using pytest.

## 🚀 Production Considerations

### Security

- Add authentication and authorization
- Implement rate limiting
- Use environment variables for sensitive data
- Add input validation and sanitization

### Performance

- Add database indexing
- Implement caching (Redis)
- Use connection pooling
- Add pagination for large datasets

### Monitoring

- Add logging (structured logging)
- Implement health checks
- Add metrics collection
- Set up error tracking

## 📝 License

This project is for demonstration purposes. Feel free to use and modify as needed.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

---

**Happy coding! 🎉**
