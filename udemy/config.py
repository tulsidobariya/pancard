import os
from os import environ

class Config(object): 
    DEBUG=False
    TESTING=False
    
    basedir = os.path.abspath(os.path.dirname(__file__))
    
    SECRET_KEY= 'pianalytix'
    #DB_NAME=""
    #DB_USERNAME=""
    #DB_PASSWORD=""
    
    UPLOADS="app/static/uploads"
    SESSION_COOKIE_SECURE= True
    DEFAULT_THEME =None
   
class ProductionConfig(Config):
    pass
    
class DevelopmentConfig(Config):
    DEBUG =True
    #DB_NAME=""
    #DB_USERNAME=""
    #DB_PASSWORD=""
    
    UPLOADS="app/static/uploads"
    SESSION_COOKIE_SECURE=False
    
class TestingConfig(Config):
    DEBUG =True
    #DB_NAME=""
    #DB_USERNAME=""
    #DB_PASSWORD=""
    UPLOADS="app/static/uploads"
    SESSION_COOKIE_SECURE=False
    
class DedugConfig(Config):
    DEBUG =False
    