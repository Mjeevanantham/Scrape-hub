from django.db import models

class ScrapingStatus(models.TextChoices):
    PENDING = 'pending', 'Pending'
    RUNNING = 'running', 'Running'
    COMPLETED = 'completed', 'Completed'
    FAILED = 'failed', 'Failed'

class ScrapingType(models.TextChoices):
    SINGLE = 'single', 'Single'
    MULTI = 'multi', 'Multi'
    API = 'api', 'API'
    SCHEDULED = 'scheduled', 'Scheduled'
    MANUAL = 'manual', 'Manual'
    AUTOMATED = 'automated', 'Automated'
    
class ScrapingCategory(models.TextChoices):
    ECOMMERCE = 'ECOM', 'E-Commerce',
    NEWS = 'NEWS', 'News'
    JOBS = 'JOBS', 'Jobs'
