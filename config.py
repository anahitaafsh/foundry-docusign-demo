import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration class"""
    
    # Microsoft Foundry Configuration (Azure AI Agent Service)
    MICROSOFT_FOUNDRY_ENDPOINT = os.getenv('MICROSOFT_FOUNDRY_ENDPOINT')
    MICROSOFT_FOUNDRY_MODEL = os.getenv('MICROSOFT_FOUNDRY_MODEL', 'gpt-4o')
    
    # DocuSign Configuration
    INTEGRATION_KEY = os.getenv('INTEGRATION_KEY')
    USER_ID = os.getenv('USER_ID')
    ACCOUNT_ID = os.getenv('ACCOUNT_ID')
    BASE_URI = os.getenv('BASE_URI', 'https://demo.docusign.net')
    SECRET_KEY = os.getenv('SECRET_KEY')
    
    # BLS (Bureau of Labor Statistics) API Configuration
    BLS_API_KEY = os.getenv('BLS_API_KEY')
    BLS_BASE_URL = os.getenv('BLS_BASE_URL', 'https://api.bls.gov/publicAPI/v2/timeseries/data')
    CPI_SERIES_ID = os.getenv('CPI_SERIES_ID', 'CUUR0000SA0')  # All items CPI for All Urban Consumers
    
    # Database Configuration
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///price_adjustment.db')
    
    # Flask Configuration
    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 8000))
    
    # Azure App Service Configuration
    WEBSITE_HOSTNAME = os.getenv('WEBSITE_HOSTNAME', '')  # Set by Azure App Service
    APP_URL = os.getenv('APP_URL', '')  # Override for custom domain
    
    # Application Settings
    MAX_RECENT_REQUESTS = 10
    DOCUMENT_EXPIRY_DAYS = 30  # Look for documents expiring in next 30 days
    
    # Scheduler Configuration
    SCHEDULED_RUN_TIME = "19:00"  # 7 PM daily
    
    @classmethod
    def get_app_url(cls):
        """Get the application URL (Azure hostname or custom domain)"""
        if cls.APP_URL:
            return cls.APP_URL.rstrip('/')
        if cls.WEBSITE_HOSTNAME:
            return f"https://{cls.WEBSITE_HOSTNAME}"
        return f"http://{cls.HOST}:{cls.PORT}"
    
    @classmethod
    def validate(cls):
        """Validate required configuration"""
        import logging
        _logger = logging.getLogger(__name__)
        
        # Check Microsoft Foundry configuration
        if not cls.MICROSOFT_FOUNDRY_ENDPOINT:
            _logger.warning("⚠️ MICROSOFT_FOUNDRY_ENDPOINT is not set. AI agent features will not work until configured.")
        
        return True
