"""
Serializers for School Configuration API.
"""
from urllib.parse import urlparse

from django.conf import settings
from rest_framework import serializers

from .models import SchoolConfiguration

LOCAL_HOSTS = {"localhost", "127.0.0.1", "0.0.0.0", "::1", "testserver"}


def _is_local_host(hostname):
    return bool(hostname) and hostname.lower() in LOCAL_HOSTS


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
        """Build an absolute media URL from the canonical public origin.

        Deliberately ignores ``request``: ``build_absolute_uri()`` derives the
        scheme and host from the incoming request, which behind the Cloudflare
        tunnel yields ``http://`` asset URLs (blocked by browsers as mixed
        content) and is additionally vulnerable to Host-header injection. When
        DEBUG is on we still keep the request-derived URL so LAN/HTTP dev works.
        """
        if not url:
            return None

        if url.startswith(("http://", "https://")):
            parsed = urlparse(url)
            if parsed.scheme == "http" and not _is_local_host(parsed.hostname):
                return "https://" + url[len("http://") :]
            return url

        if settings.DEBUG and request:
            return request.build_absolute_uri(url)

        origin = (getattr(settings, "PUBLIC_ORIGIN", "") or "").rstrip("/")
        if origin:
            return origin + "/" + url.lstrip("/")
        return url

    def get_logo_url(self, obj):
        if obj.logo:
            return self._build_secure_url(self.context.get("request"), obj.logo.url)
        return None

    def get_header_logo_url(self, obj):
        if obj.header_logo:
            return self._build_secure_url(self.context.get("request"), obj.header_logo.url)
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