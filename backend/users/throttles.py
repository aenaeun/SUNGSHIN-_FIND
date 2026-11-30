from rest_framework.throttling import ScopedRateThrottle


class EmailSendRateThrottle(ScopedRateThrottle):
    """같은 이메일 주소 기준으로 인증 코드 발송 횟수를 제한한다 (1분에 1회)."""

    scope = 'email_send'

    def get_cache_key(self, request, view):
        email = (request.data.get('email') or '').strip().lower()
        if not email:
            # 이메일 값이 비어 있으면 IP 기준으로 폴백
            ident = self.get_ident(request)
        else:
            ident = email

        return self.cache_format % {
            'scope': self.scope,
            'ident': ident,
        }