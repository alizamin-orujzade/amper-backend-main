from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import smart_bytes, smart_str


class UUIDConvertor:

    @staticmethod
    def encode(param):
        return urlsafe_base64_encode(smart_bytes(param))
    
    @staticmethod
    def decode(param):
        return smart_str(urlsafe_base64_decode(param))

