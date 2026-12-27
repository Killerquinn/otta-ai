from rest_framework.exceptions import APIException

class RewriteError(Exception):
    pass

class RewriteUnavailable(APIException):
    status_code = 502
    default_detail = 'rewrite service temporarily unavailable.'
    default_code = 'rewrite_unavailable'