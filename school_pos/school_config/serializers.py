"""
Serializers for School Configuration API.
"""
from rest_framework import serializers
from .models import SchoolConfiguration


class SchoolConfigurationSerializer(serializers.ModelSerializer):
    full_address = serializers.CharField(source='get_full_address', read_only=True)
    contact_info = serializers.CharField(source='get_contact_info', read_only=True)
    logo_url = serializers.SerializerMethodField()
    header_logo_url = serializers.SerializerMethodField()

    class Meta:
        model = SchoolConfiguration
        fields = [
            'id',
            'school_name',
            'school_short_name',
            'tagline',
            'address_line1',
            'address_line2',
            'city',
            'province',
            'zip_code',
            'country',
            'full_address',
            'phone_number',
            'mobile_number',
            'email',
            'website',
            'logo',
            'logo_url',
            'header_logo',
            'header_logo_url',
            'receipt_header_text',
            'receipt_footer_text',
            'student_id_prefix',
            'current_academic_year',
            'facebook_url',
            'twitter_url',
            'instagram_url',
            'maintenance_mode',
            'maintenance_message',
            'contact_info',
            'updated_at'
        ]
        read_only_fields = ['id', 'updated_at', 'full_address', 'contact_info']

    def _build_secure_url(self, request, url):
        """Build absolute URL with HTTPS for production domains."""
        if request:
            absolute_url = request.build_absolute_uri(url)
        else:
            absolute_url = url
        
        # Force HTTPS for media/logo URLs in production or when behind proxy
        if absolute_url.startswith('http://'):
            force_https = False
            
            # Check X-Forwarded-Proto header (set by Cloudflare)
            if request and request.META.get('HTTP_X_FORWARDED_PROTO') == 'https':
                force_https = True
            
            # Check if not in DEBUG mode (production)
            from django.conf import settings
            if not settings.DEBUG:
                force_https = True
            
            # Check if it's a production domain
            if any(domain in absolute_url for domain in ['darkzhub.asia', 'sms2-api.darkzhub.asia', 'gw.darkzhub.asia', 'sms.darkzhub.asia', 'frontend.reperiajames.workers.dev', 'sms-2-production.up.railway.app']):
                force_https = True
            
            # Also force HTTPS for media/logo URLs regardless of DEBUG mode
            # when accessed via production domains or behind proxy
            if '/media/' in absolute_url or '/school_config/logos/' in absolute_url:
                # Check if the host is a production domain (not localhost)
                from urllib.parse import urlparse
                parsed = urlparse(absolute_url)
                host = parsed.hostname
                if host and host not in ['localhost', '127.0.0.1', '0.0.0.0']:
                    force_https = True
            
            if force_https:
                return absolute_url.replace('http://', 'https://', 1)
        return absolute_url

    def get_logo_url(self, obj):
        if obj.logo:
            request = self.context.get('request')
            if request:
                return self._build_secure_url(request, obj.logo.url)
            return self._build_secure_url(None, obj.logo.url)
        return None

    def get_header_logo_url(self, obj):
        if obj.header_logo:
            request = self.context.get('request')
            if request:
                return self._build_secure_url(request, obj.header_logo.url)
            return self._build_secure_url(None, obj.header_logo.url)
        return None


class SchoolConfigurationUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = SchoolConfiguration
        fields = [
            'school_name',
            'school_short_name',
            'tagline',
            'address_line1',
            'address_line2',
            'city',
            'province',
            'zip_code',
            'country',
            'phone_number',
            'mobile_number',
            'email',
            'website',
            'logo',
            'header_logo',
            'receipt_header_text',
            'receipt_footer_text',
            'student_id_prefix',
            'current_academic_year',
            'facebook_url',
            'twitter_url',
            'instagram_url',
            'maintenance_mode',
            'maintenance_message',
        ]