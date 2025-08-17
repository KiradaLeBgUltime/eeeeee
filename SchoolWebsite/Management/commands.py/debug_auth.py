from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token

User = get_user_model()

class Command(BaseCommand):
    help = 'Debug authentication issues'

    def add_arguments(self, parser):
        parser.add_argument('username', type=str, help='Username to debug')

    def handle(self, *args, **options):
        username = options['username']

        try:
            user = User.objects.get(username=username)
            self.stdout.write(f'=== User Debug Info ===')
            self.stdout.write(f'User: {user.username}')
            self.stdout.write(f'Is Active: {user.is_active}')
            self.stdout.write(f'Is Staff: {user.is_staff}')
            self.stdout.write(f'Is Superuser: {user.is_superuser}')
            
            # Check token
            try:
                token = Token.objects.get(user=user)
                self.stdout.write(f'Token exists: {token.key}')
                self.stdout.write(f'Token created: {token.created}')
            except Token.DoesNotExist:
                self.stdout.write('No token found - creating one...')
                token = Token.objects.create(user=user)
                self.stdout.write(f'New token created: {token.key}')
            
            # Test with curl command
            self.stdout.write(f'\n=== Test Commands ===')
            self.stdout.write('Test login:')
            self.stdout.write(f'curl -X POST http://127.0.0.1:8000/api/admin/login/ -H "Content-Type: application/json" -d \'{{"username": "{username}", "password": "your_password"}}\'')
            self.stdout.write('\nTest overview with token:')
            self.stdout.write(f'curl -H "Authorization: Token {token.key}" http://127.0.0.1:8000/api/overview/')
            
        except User.DoesNotExist:
            self.stdout.write(
                self.style.ERROR(f'User "{username}" does not exist.')
            )
